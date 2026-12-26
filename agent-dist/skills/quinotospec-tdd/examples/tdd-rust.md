# TDD Example — Rust

## RED

```rust
#[test]
fn slugifies_a_title() {
    assert_eq!(slugify("Hello World"), "hello-world");
}
```

```bash
cargo test slugifies_a_title
```

Expected result: fails because `slugify` doesn't exist yet or produces an incorrect value.

## GREEN

```rust
pub fn slugify(value: &str) -> String {
    value.to_lowercase().replace(' ', "-")
}
```

```bash
cargo test slugifies_a_title
```

Expected result: passes.

## REFACTOR

```rust
pub fn slugify(value: &str) -> String {
    value
        .chars()
        .map(|character| {
            if character.is_ascii_alphanumeric() {
                character.to_ascii_lowercase()
            } else {
                '-'
            }
        })
        .collect()
}
```

```bash
cargo test slugifies_a_title
cargo test
```

Add cases for accents, hyphens and empty inputs before changing the behavior.
