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
