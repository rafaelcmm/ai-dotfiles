---
name: medusa-testing
description: >-
  Write and debug automated tests for a Medusa v2 backend with `@medusajs/test-utils`: Jest setup,
  `medusaIntegrationTestRunner`, `moduleIntegrationTestRunner`, database snapshot and restore
  between tests, authenticated and publishable-key requests, workflow errors, compensation and
  long-running workflows. Use when asked to "test a Medusa module", "add integration tests" for an
  API route or workflow, or when seeded data vanishes between tests, a test gets 401 or 400 on
  `/admin` or `/store`, or `database "medusa-...-integration-1" does not exist` appears. Not for
  storefront or browser tests.
---

# Medusa v2 testing

Verified 2026-12-31 against Medusa **v2.25.9** (documentation and `develop` source). Statements
marked *(source)* come from the runner's code rather than its documentation, so re-check them
after an upgrade.

## Pick the runner

| Under test | Runner | Location | Script |
|---|---|---|---|
| API route, middleware, validator | `medusaIntegrationTestRunner`, `api` | `integration-tests/http/*.spec.ts` | `test:integration:http` |
| Workflow, link, subscriber effect | `medusaIntegrationTestRunner`, `getContainer` | `integration-tests/http/*.spec.ts` | `test:integration:http` |
| One module's service | `moduleIntegrationTestRunner` | `src/modules/<name>/__tests__/*.spec.ts` | `test:integration:modules` |
| Pure function | plain Jest | `src/**/__tests__/*.unit.spec.ts` | `test:unit` |

Both runners need a reachable PostgreSQL server. They read `DB_HOST`, `DB_PORT`, `DB_USERNAME` and
`DB_PASSWORD` (defaults `localhost`, `5432`, `postgres`, empty), **not `DATABASE_URL`**. Point them
at a disposable server: they create and drop databases.

## Setup

```bash
npm install --save-dev @medusajs/test-utils@<same version as @medusajs/medusa> jest @types/jest @swc/jest
```

The documentation installs `@latest`. In a project that is not on the latest release, use the
project's own version: Medusa releases all its packages in lockstep.

```js
// jest.config.js
const { loadEnv } = require("@medusajs/framework/utils")
loadEnv("test", process.cwd())

module.exports = {
  transform: {
    "^.+\\.[jt]s$": ["@swc/jest", {
      jsc: { parser: { syntax: "typescript", decorators: true }, target: "es2021" },
    }],
  },
  testEnvironment: "node",
  moduleFileExtensions: ["js", "ts", "json"],
  modulePathIgnorePatterns: ["dist/"],
  setupFiles: ["./integration-tests/setup.js"],
}

if (process.env.TEST_TYPE === "integration:http") {
  module.exports.testMatch = ["**/integration-tests/http/*.spec.[jt]s"]
} else if (process.env.TEST_TYPE === "integration:modules") {
  module.exports.testMatch = ["**/src/modules/*/__tests__/**/*.[jt]s"]
} else if (process.env.TEST_TYPE === "unit") {
  module.exports.testMatch = ["**/src/**/__tests__/**/*.unit.spec.[jt]s"]
}
```

```js
// integration-tests/setup.js (before v2.11.0 the path is "@mikro-orm/core")
const { MetadataStorage } = require("@medusajs/framework/mikro-orm/core")
MetadataStorage.clear()
```

```json
"test:integration:http": "TEST_TYPE=integration:http NODE_OPTIONS=--experimental-vm-modules jest --silent=false --runInBand --forceExit",
"test:integration:modules": "TEST_TYPE=integration:modules NODE_OPTIONS=--experimental-vm-modules jest --silent=false --runInBand --forceExit",
"test:unit": "TEST_TYPE=unit NODE_OPTIONS=--experimental-vm-modules jest --silent --runInBand --forceExit"
```

Two consequences of those `testMatch` globs:

- `integration-tests/http/*.spec.ts` is not recursive. A spec in a subdirectory never runs, and
  nothing reports it. Widen the glob before nesting.
- The modules glob matches every file under `__tests__`, so a helper or fixture there is executed
  as a test file. Keep helpers outside `__tests__`.

Every runner-based file ends with `jest.setTimeout(60 * 1000)`.

## Database lifecycle: where to seed

This decides whether seeded data exists when a test runs.

**`medusaIntegrationTestRunner`** *(source)*. The app boots once per call. The runner snapshots the
database immediately before the **first** test, then restores that snapshot before every later
test. After each test it waits for running workflow executions.

| Seed location | Result |
|---|---|
| `beforeAll` at the top of `testSuite` | In the snapshot, present in every test |
| `beforeEach` | Re-created after each restore, always present |
| `beforeAll` of a `describe` that is not first | Runs after the snapshot was taken, then the restore **erases it** |
| Inside a test | Gone before the next test |

For an expensive seed that belongs to a later `describe`, finish its `beforeAll` with
`await dbUtils.snapshot()`. The runner skips the next restore and uses the new snapshot from then
on. That snapshot also carries whatever the database held at that moment into later blocks.

Teardown hooks that delete records are unnecessary with this lifecycle.

**`moduleIntegrationTestRunner`** *(source)*. Tables and the module instance are created before
**each** test and cleared after it, so `service` is unusable in `beforeAll`. Seed in `beforeEach`.

## Route tests

`api` is an axios instance *(source)*: a non-2xx response **rejects**. Assert on the rejection:

```ts
const error = await api.post("/admin/brands", {}, { headers }).catch((e) => e)
expect(error.response.status).toEqual(400)
```

Awaiting the call and then checking `response.status` for 400 can never pass.

```ts
// integration-tests/http/brands.spec.ts
import { medusaIntegrationTestRunner } from "@medusajs/test-utils"
import {
  ContainerRegistrationKeys, generateJwtToken, Modules,
} from "@medusajs/framework/utils"

medusaIntegrationTestRunner({
  testSuite: ({ api, getContainer }) => {
    const headers: Record<string, string> = {}

    beforeAll(async () => {
      const container = getContainer()
      const user = await container.resolve(Modules.USER)
        .createUsers({ email: "admin@example.com" })
      const identity = await container.resolve(Modules.AUTH).createAuthIdentities({
        provider_identities: [{ provider: "emailpass", entity_id: "admin@example.com" }],
        app_metadata: { user_id: user.id },
      })
      const { projectConfig } = container.resolve(ContainerRegistrationKeys.CONFIG_MODULE)
      const token = generateJwtToken(
        { actor_id: user.id, actor_type: "user", auth_identity_id: identity.id },
        {
          secret: projectConfig.http.jwtSecret,
          expiresIn: "1d",
          jwtOptions: projectConfig.http.jwtOptions,
        }
      )
      headers.authorization = `Bearer ${token}`
    })

    it("lists brands for an admin", async () => {
      const response = await api.get("/admin/brands", { headers })
      expect(response.status).toEqual(200)
    })

    it("rejects an anonymous request", async () => {
      const error = await api.get("/admin/brands").catch((e) => e)
      expect(error.response.status).toEqual(401)
    })
  },
})

jest.setTimeout(60 * 1000)
```

- **Sign with the resolved `jwtSecret`.** The documentation's example hardcodes `"supersecret"`,
  which is only the non-production default. With `JWT_SECRET` set in the test environment, the
  hardcoded version returns 401.
- **`/store` routes need a publishable key.** Create one with `createApiKeysWorkflow` from
  `@medusajs/medusa/core-flows` (`type: "publishable"`, `title`, `created_by`) and send its `token`
  as `x-publishable-api-key`.
- **Customers** use `Modules.CUSTOMER`, `actor_type: "customer"` and
  `app_metadata: { customer_id }`. Medusa's own step writes the key as `${actorType}_id` *(source)*;
  the documentation's customer example shows `user_id`.
- **RBAC enabled**: a user also needs a role assignment, otherwise admin routes refuse it *(source)*.
- **Uploads**: pass a `form-data` instance as the body and spread `form.getHeaders()` into `headers`.
- **Feature flags**: pass `env: { FF_NAME: true }` to the runner. It is applied before
  `medusa-config.ts` loads *(source)*.

## Workflow tests

Run the workflow against the container: `await myWorkflow(getContainer()).run({ input })`.

**Expected failure**: pass `throwOnError: false` and read `errors`.

```ts
const { errors } = await createBrandWorkflow(getContainer())
  .run({ input: { name: "" }, throwOnError: false })
expect(errors).toHaveLength(1)
expect(errors[0].error.message).toBe("Name is required")
```

**Compensation**: a workflow test that only checks the error leaves rollback untested. Force a late
step to fail, then query for what the earlier steps wrote:

```ts
const [brands] = await getContainer().resolve(BRAND_MODULE)
  .listAndCountBrands({ name: "Rolled back" })
expect(brands).toHaveLength(0)
```

**Long-running workflows** return before they finish. In order:

1. `const { transaction } = await workflow(container).run()`.
2. Resolve `Modules.WORKFLOW_ENGINE`; `subscribe({ workflowId, transactionId, subscriberId, subscriber })`
   and resolve a promise when `data.eventType === "onFinish"`.
3. Call `setStepSuccess({ idempotencyKey: { action: TransactionHandlerType.INVOKE, transactionId,
   stepId, workflowId }, stepResponse: new StepResponse(...) })` once per async step that waits for
   an external signal.
4. Await the promise, assert on `data.result`, and unsubscribe.

Subscribe before step 3. A workflow that finishes first leaves the promise pending until the Jest
timeout.

**Subscriber side effects**: `await utils.waitWorkflowExecutions()` waits for workflows. It does not
wait for a subscriber that does its work outside one.

## Module tests

```ts
import { moduleIntegrationTestRunner } from "@medusajs/test-utils"
import { BLOG_MODULE } from ".."
import BlogModuleService from "../service"
import Post from "../models/post"

moduleIntegrationTestRunner<BlogModuleService>({
  moduleName: BLOG_MODULE,
  moduleModels: [Post],
  resolve: "./src/modules/blog",
  moduleOptions: { apiKey: "test" },
  testSuite: ({ service }) => {
    it("creates a post", async () => {
      const post = await service.createPosts({ title: "Hello" })
      expect(post.title).toEqual("Hello")
    })
  },
})

jest.setTimeout(60 * 1000)
```

- A module **without data models** needs a dummy `model.define(...)` in `moduleModels`. Otherwise no
  database is created and the run fails with `database "medusa-...-integration-1" does not exist`
  or times out.
- Only this module is loaded. Pass other dependencies through `injectedDependencies`, keyed by
  registration name. A `MockEventBusService` is injected by default *(source)*; it discards events.
- The schema comes from the models, so a green module test says nothing about the committed
  **migration**. The app runner does run migrations; keep at least one test there per module.

## Failure table

| Symptom | Likely cause |
|---|---|
| Data seeded in `beforeAll` missing | Later `describe`, or the module runner. See the lifecycle section |
| A documented hook has no effect | Written as `afterAll(() => async () => {...})`, as the API-route documentation page shows it. That returns a function Jest never calls. Write `afterAll(async () => {...})` |
| 401 on `/admin` | Token signed with a different secret than `projectConfig.http.jwtSecret` |
| 400 on `/store` | Missing `x-publishable-api-key` |
| Table does not exist, app runner only | Migration not generated: `npx medusa db:generate <module>` |
| Leftover `medusa-*-integration-*` databases | Expected from the module runner, which reuses its database |

## Sources

Opened 2026-12-31.

- https://docs.medusajs.com/learn/debugging-and-testing/testing-tools and its `modules-tests`,
  `integration-tests`, `integration-tests/api-routes`, `integration-tests/workflows` pages
- https://docs.medusajs.com/resources/test-tools-reference/medusaIntegrationTestRunner
- https://docs.medusajs.com/resources/test-tools-reference/moduleIntegrationTestRunner
- https://github.com/medusajs/medusa at `15f04e74b171`: `packages/medusa-test-utils/src/medusa-test-runner.ts`,
  `module-test-runner.ts`, `database.ts`; `integration-tests/helpers/create-admin-user.ts`;
  `packages/core/core-flows/src/auth/steps/set-auth-app-metadata.ts`;
  `packages/core/framework/src/config/config.ts`
