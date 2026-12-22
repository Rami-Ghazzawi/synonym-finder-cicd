             YOUR UBUNTU MACHINE
                  (Host)
                     |
          +----------+----------+
          |                     |
          v                     v
     Client Side           Server Side
      VS Code              Docker
          |                     |
          | SSH                 |
          +-------------------->|
                                |
                     +----------+----------+
                     |                     |
                     v                     v
                  Jenkins              Application
                     |                 Container
                     |                     |
                     v                     v
                  GitHub              Flask + SQLite
                     |
                     |
               Docker Build
                     |
                     v
              New Deployment
------------------------------------------------------------------------
**PORTS:**
`1. Jenkins Dashboard: 8040`
`2. Application: 8081`
