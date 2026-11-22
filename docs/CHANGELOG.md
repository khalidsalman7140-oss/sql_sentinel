# 4.0 incremental release

- Removed the previous project's seeded personal identity, portrait, personal routes and branded historical documents; no replacement personal identity was introduced. Academic identity and opt-in editable team text profiles.
- Existing agent/model/outbox, central database, session authorization, bilingual evidence assistant, reporting and Telegram polling were retained. Original deployed model and normalizer were checked byte-for-byte.
- Central loads the same hash-verified model artifact and exposes authenticated static analysis; no execution, URL fetching, or raw input persistence. Agent alerts must match the central model identity and threshold.
- Added bilingual navigation and layout direction, mobile adjustments, opt-in alert sound, optional site origin, health details and notification delivery history. Some technical labels and provider response details remain English.
- Telegram accepts group IDs for notifications, private users only for reports, and supports an automatic-notifications toggle. Delivery retries are recorded; event IDs prevent duplicate event ingestion, not ambiguous remote delivery retries.
- Render deploys one Web Service with all central features and persistent data. Linux and Windows launchers create a local environment. The remote Linux agent remains external. Remove prior deployment artifacts containing personal metadata from old repositories or backups separately.
- Initial regression exposed a case mismatch after changing the inspection header; fixed the emitted header and reran the full local suite successfully. Initial failure and final results are in reports/.
- Not externally verified: Windows runtime, Render deployment, real Telegram/OpenAI accounts, SSH tunnel across hosts, reboot-based systemd verification, and physical phone/OS. No WhatsApp/SMS/voice integration or authorization to test outside the local fixture.
