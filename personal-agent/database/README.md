# Private memory setup

The SQL file defines an owner-only memory table. It has not been applied to Supabase. Use a separate project for the agent if GILSE contains other data. Do not commit credentials or personal memories to this public repository. Create a user through Supabase Auth and access the table using an authenticated session. The agent currently has no database integration. A backend and authentication flow are still needed before automatic memory or scheduled private tasks can work.
