# Page Fault Handling

```mermaid
flowchart TD
    A[CPU issues memory reference] --> B{TLB hit?}
    B -->|Yes| Z[Access physical memory]
    B -->|No| C{Page table entry valid?}
    C -->|Valid| D[Update TLB] --> Z
    C -->|Invalid bit set| E[Trap to OS: page fault]
    E --> F{Legal address?}
    F -->|No| G[Terminate process: segmentation fault]
    F -->|Yes| H[Save process state and registers]
    H --> I{Free frame available?}
    I -->|Yes| K[Pick free frame]
    I -->|No| J[Run page replacement: FIFO / LRU / Clock]
    J --> J2{Victim page dirty?}
    J2 -->|Yes| J3[Write victim to disk]
    J2 -->|No| K
    J3 --> K
    K --> L[Schedule disk read of the page into frame]
    L --> M[Process waits; CPU runs another process]
    M --> N[Disk interrupt: I/O complete]
    N --> O[Update page table: set valid bit and frame number]
    O --> P[Restore state; restart faulting instruction]
    P --> A

    style E fill:#ffe3e3,stroke:#c92a2a
    style G fill:#c92a2a,color:#fff
    style Z fill:#d3f9d8,stroke:#2f9e44
    style J fill:#fff3bf,stroke:#f08c00
```

**Key idea:** a page fault is not an error. It is the OS loading a page on demand. Only an access to an address outside the process's address space is fatal.
