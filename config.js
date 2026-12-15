// Online settings (Supabase) for the A2 app – its own project, separate from A1 (own logins and progress).
// Both values are public by design: the "publishable" key only allows what the database's row-level security rules
// allow (each person can read and write only their own progress row).
// On this computer (localhost) these are ignored and the local server.py is used.
window.A2_CLOUD = {
  url: 'https://akjmhscagheplqpncmth.supabase.co',
  key: 'sb_publishable_-PWct7HjZzRMgSH9-kCzGA_0d7VcuSd',
};
