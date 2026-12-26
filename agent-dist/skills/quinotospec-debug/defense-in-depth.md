# Defense in depth

## Principle

Fix the root cause in its responsible layer and add defenses only at boundaries where an invalid value can cause harm.

## Layers

1. **Domain**: validate invariants and reject impossible data.
2. **Boundary**: validate schema, format and permissions.
3. **Integration**: limit retries, timeouts and payloads.
4. **Persistence**: use constraints, keys and safe migrations.
5. **Observability**: log minimum context without secrets.

## Rules

- Do not shield a root cause with more conditionals.
- Each defense has a test and an actionable message.
- Repeated validation must have a security or contract reason.
- Avoid silencing errors that hide data loss.
- Review existing defenses before adding another one.

## Checklist

- [ ] The root cause has its own fix.
- [ ] The defense is at the correct boundary.
- [ ] The failure is observed even if the defense exists.
- [ ] The test demonstrates the defense behavior.
- [ ] No sensitive data is logged.
