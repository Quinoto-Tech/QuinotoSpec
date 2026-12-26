# Example: Node.js Express with QuinotoSpec

Example project showing QuinotoSpec with Node.js + Express + Jest.

## Stack

- **Language**: JavaScript (Node.js 18+)
- **Framework**: Express
- **Package Manager**: npm
- **Testing**: Jest + Supertest

## Structure

```
node-express/
├── .quinoto-spec/           # Generated with /quinotospec.init (see full demo in python-fastapi)
│   ├── discovery/           # 8 discovery files
│   ├── proposals/           # Technical proposals
│   └── prefix-registry.md   # Registered prefixes
├── src/
│   ├── index.js             # Express application
│   └── routes/
│       └── users.js         # User endpoints
├── tests/
│   └── users.test.js        # User tests
├── package.json
└── README.md
```

## Setup

```bash
# Install dependencies
npm install

# Run application
npm start

# Run tests
npm test

# Run with coverage
npm run test:coverage
```

## Usage with QuinotoSpec

### 1. Discovery
```bash
@quinotospec.discovery
```

### 2. Create Proposal
```bash
@quinotospec.create-proposal
# Description: "Add JWT authentication with refresh tokens"
```

### 3. Generate User Stories
```bash
@quinotospec.create-user-stories --slug auth-jwt
```

### 4. Generate Tasks
```bash
@quinotospec.create-tasks --slug auth-jwt
```

### 5. Implement
```bash
@quinotospec.apply --task-id TSK-AUTH-001
```

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Health check |
| GET | `/users` | List users |
| POST | `/users` | Create user |
| GET | `/users/:id` | Get user |
