# Patent & Intellectual Property Notice

## Patent Grant

FinMate is licensed under the Apache License, Version 2.0. Under Section 3 of the Apache License 2.0, each Contributor grants a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, subject to the defensive termination clause if patent litigation is instituted against any entity alleging that the Work or a Contribution constitutes direct or contributory patent infringement.

## Novel Technical Components

The following technical architectures and workflows in FinMate are documented for prior-art clarity and defensive patent protection:

1. **Local-First Financial Synchronization & Biometric Gate**: Secure token storage (`flutter_secure_storage`) paired with hardware-backed biometric authentication (`local_auth`) gating local SQLite/PostgreSQL financial state.
2. **Timezone-Aware Scheduled Financial Reminders**: Deterministic local notification scheduling (`flutter_local_notifications` + `timezone`) synchronized with backend reminder records.
3. **Real-Time Market & Financial Tips Pipeline**: Live market data ingestion (`yfinance`) combined with user budget and transaction analytics.

## Copyright

Copyright 2025-2026 FinMate Contributors. All rights reserved under the terms of the Apache License, Version 2.0.
