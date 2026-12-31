globalThis.GUIDE_DATA = {
  "version": "1.0.0",
  "schema": 1,
  "sources_checked": "2026-12-31",
  "platforms": {
    "windows": "Windows",
    "macos": "macOS",
    "ubuntu": "Ubuntu",
    "debian": "Debian",
    "omarchy": "Omarchy",
    "linux": "Other Linux"
  },
  "roles": {
    "personal": "Personal account",
    "managed_member": "Managed workspace member",
    "workspace_admin": "Workspace administrator"
  },
  "templates": {
    "public_research": {
      "label": "Public research",
      "prompt": "Compare three public sources on a topic I select. Return a concise answer with links, dates and unresolved questions. Do not sign in, purchase anything or change settings."
    },
    "calendar_review": {
      "label": "Calendar review",
      "prompt": "Review my explicitly connected calendar for the next day. Flag conflicts and changes, and link the relevant entries. Do not edit or invite anyone."
    },
    "email_drafts": {
      "label": "Email drafts",
      "prompt": "Review the explicitly selected email threads and prepare suggested replies for my review. Do not send, change labels or forward messages."
    },
    "project_check": {
      "label": "Project checkpoint",
      "prompt": "Review the project records I explicitly provide. Identify completed work, evidence, blockers and the next concrete step. Do not create external changes or duplicate pending work."
    },
    "software_review": {
      "label": "Software review",
      "prompt": "Review the selected source revision and report reproducible issues with test evidence. Use a separate reviewed task for changes. Do not merge, deploy or spend money."
    }
  },
  "links": {
    "open_dots": "https://chatgpt.com/dots",
    "start": "https://help.openai.com/en/articles/20001530-getting-started-with-your-dot",
    "learn": "https://learn.chatgpt.com/docs/dots/getting-started",
    "computers": "https://learn.chatgpt.com/docs/dots/computers-and-apps",
    "tasks": "https://learn.chatgpt.com/docs/dots/tasks-and-memory",
    "workspace": "https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces",
    "privacy": "https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs",
    "usage": "https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits",
    "status": "https://status.openai.com/",
    "support": "https://help.openai.com/"
  },
  "cadences": {
    "daily": "each day",
    "weekdays": "each weekday",
    "weekly": "once each week"
  },
  "timezones": [
    "UTC",
    "America/Los_Angeles",
    "America/Denver",
    "America/Chicago",
    "America/New_York",
    "Europe/London",
    "Europe/Paris",
    "Asia/Tokyo",
    "Asia/Kolkata",
    "Australia/Sydney"
  ],
  "defaults": {
    "schema": 1,
    "platform": "linux",
    "role": "personal",
    "client": "desktop_web",
    "template": "public_research",
    "schedule": null
  }
};
