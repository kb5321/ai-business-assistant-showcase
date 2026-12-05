# AI Business Assistant — System Architecture

**Version:** 1.0  
**Last Updated:** December 5, 2026  
**Classification:** Public Technical Showcase

## 1. System Architecture Overview

The AI Business Assistant integrates conversational artificial intelligence, business workflow automation, relational data persistence, and external communication services within a modular software architecture.

```mermaid
flowchart TD
    Customer["Customer"]
    Admin["Administrator"]

    subgraph Presentation["Presentation Layer"]
        Chat["Conversational AI Interface"]
        Dashboard["Administrative Dashboard"]
    end

    subgraph Application["Application Layer — FastAPI"]
        API["REST API and Routing"]
        Auth["Authentication and RBAC"]
        Audit["Audit Logging"]
    end

    subgraph Business["Business Service Layer"]
        Clients["Client Management"]
        Leads["Lead Management"]
        Appointments["Appointment Management"]
        SMS["SMS Management"]
        AI["Conversational AI Processing"]
    end

    subgraph Persistence["Data Access Layer"]
        Repositories["Repository Components"]
        DBAccess["Database Access"]
        DB[("PostgreSQL")]
    end

    subgraph External["External Integrations"]
        OpenAI["OpenAI API"]
        Twilio["Twilio SMS API"]
    end

    Customer --> Chat
    Admin --> Dashboard
    Chat --> API
    Dashboard --> API

    API --> Auth
    API --> Audit
    API --> Clients
    API --> Leads
    API --> Appointments
    API --> SMS
    API --> AI

    AI --> OpenAI
    AI --> Leads
    SMS --> Twilio

    Clients --> DBAccess
    Leads --> DBAccess
    Appointments --> DBAccess
    SMS --> Repositories
    Audit --> Repositories
    Repositories --> DBAccess
    DBAccess --> DB

    classDef presentation fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef application fill:#E0E7FF,stroke:#4F46E5,color:#1E1B4B
    classDef business fill:#D1FAE5,stroke:#059669,color:#064E3B
    classDef persistence fill:#FEF3C7,stroke:#D97706,color:#78350F
    classDef external fill:#F3E8FF,stroke:#9333EA,color:#581C87

    class Chat,Dashboard presentation
    class API,Auth,Audit application
    class Clients,Leads,Appointments,SMS,AI business
    class Repositories,DBAccess,DB persistence
    class OpenAI,Twilio external
```

## 2. Conversational AI Workflow

The conversational AI component transforms natural language interactions into structured business information.

```mermaid
flowchart TD
    A["Customer Message"] --> B["Conversation Context"]
    B --> C["OpenAI Processing"]
    C --> D["Intent Detection"]
    D --> E["Information Extraction"]
    E --> F["Application Validation"]
    F --> G{"Required Information Complete?"}
    G -->|No| H["Request Clarification"]
    H --> A
    G -->|Yes| I["Create Structured Lead"]
    I --> J[("PostgreSQL")]
    I --> K["CRM Workflow"]

    classDef ai fill:#E0E7FF,stroke:#4F46E5,color:#1E1B4B
    classDef validation fill:#FEF3C7,stroke:#D97706,color:#78350F
    classDef business fill:#D1FAE5,stroke:#059669,color:#064E3B

    class B,C,D,E ai
    class F,G,H validation
    class I,J,K business
```

This workflow combines AI-driven language processing with deterministic application validation and structured business operations.

## 3. Development and Deployment Architecture

```mermaid
flowchart TD
    Developer["Developer Workstation"]

    subgraph Local["Local Development"]
        Docker["Docker Compose"]
        App["FastAPI Application"]
        DB[("PostgreSQL")]
        Docker --> App
        Docker --> DB
        App --> DB
    end

    subgraph CI["CI/CD Pipeline"]
        GitHub["GitHub Repository"]
        Actions["GitHub Actions"]
        Tests["Automated Testing"]
        Build["Build Validation"]
        GitHub --> Actions
        Actions --> Tests
        Tests --> Build
    end

    subgraph Cloud["Azure Deployment Target"]
        Azure["Azure App Service"]
        AzureDB[("Azure PostgreSQL")]
        Azure --> AzureDB
    end

    Developer --> Docker
    Developer --> GitHub
    Build --> Azure

    classDef local fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef pipeline fill:#D1FAE5,stroke:#059669,color:#064E3B
    classDef cloud fill:#E0E7FF,stroke:#4F46E5,color:#1E1B4B

    class Docker,App,DB local
    class GitHub,Actions,Tests,Build pipeline
    class Azure,AzureDB cloud
```

## 4. Architectural Characteristics

- Modular application architecture
- Separation of concerns
- REST API-based communication
- Business service abstraction
- Incremental adoption of repository components
- Relational data persistence
- External AI and communication integrations
- Authentication and role-based authorization
- Automated unit and integration testing
- Containerized development environments
- Cloud-oriented deployment automation

## 5. Related Documentation

- [Software Architecture](../docs/architecture.md)
- [Project Overview](../README.md)

---

## Public Showcase Notice

These diagrams represent the conceptual architecture of the AI Business Assistant.

They intentionally omit proprietary implementation details, internal configuration, credentials, production data, and sensitive infrastructure information.

The commercial application is maintained separately in a private repository.
