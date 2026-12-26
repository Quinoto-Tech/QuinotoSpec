# TDD Example — TypeScript

## RED

```typescript
import { describe, expect, it } from "vitest";
import { formatUserName } from "../src/user-name";

describe("formatUserName", () => {
  it("combines first and last name", () => {
    expect(formatUserName("Ada", "Lovelace")).toBe("Ada Lovelace");
  });
});
```

```bash
npm test -- --run src/user-name.test.ts
```

Expected result: fails because `formatUserName` doesn't exist yet or doesn't return the expected value.

## GREEN

```typescript
export function formatUserName(firstName: string, lastName: string): string {
  return `${firstName} ${lastName}`.trim();
}
```

```bash
npm test -- --run src/user-name.test.ts
```

Expected result: passes.

## REFACTOR

```typescript
export function formatUserName(firstName: string, lastName: string): string {
  return [firstName, lastName]
    .map((value) => value.trim())
    .filter(Boolean)
    .join(" ");
}
```

```bash
npm test -- --run src/user-name.test.ts
npm test
```

The behavior does not change and the full suite remains green.
