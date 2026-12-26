# Example: Rust Axum with QuinotoSpec

Example project showing QuinotoSpec with Rust + Axum.

## Stack

- **Language**: Rust
- **Framework**: Axum
- **Package Manager**: Cargo
- **Testing**: cargo test

## Structure

```
rust-axum/
├── .quinoto-spec/           # Generated with /quinotospec.init (see full demo in python-fastapi)
│   ├── discovery/           # 8 discovery files
│   ├── proposals/           # Technical proposals
│   └── prefix-registry.md   # Registered prefixes
├── src/
│   ├── main.rs              # Axum application
│   ├── routes/
│   │   └── users.rs         # User endpoints
│   └── models/
│       └── user.rs          # Data models
├── tests/
│   └── api_tests.rs         # API tests
├── Cargo.toml
└── README.md
```

## Setup

```bash
# Build project
cargo build

# Run application
cargo run

# Run tests
cargo test

# Run with coverage (requires cargo-tarpaulin)
cargo tarpaulin --out Html
```

## Usage with QuinotoSpec

### 1. Discovery
```bash
@quinotospec.discovery
```

### 2. Create Proposal
```bash
@quinotospec.create-proposal
# Description: "Implement Redis cache system for responses"
```

### 3. Generate User Stories
```bash
@quinotospec.create-user-stories --slug redis-cache
```

### 4. Generate Tasks
```bash
@quinotospec.create-tasks --slug redis-cache
```

### 5. Implement
```bash
@quinotospec.apply --task-id TSK-CACHE-001
```

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Health check |
| GET | `/users` | List users |
| POST | `/users` | Create user |
| GET | `/users/:id` | Get user |
| DELETE | `/users/:id` | Delete user |
