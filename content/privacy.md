# Privacy policy

**Effective [date of Dan's OK].** This policy covers the apps at apps.dandillinger.com: Phaseplan and the householdai email bots.

## Who we are

These apps are built by Doug Fir Ventures LLC for the personal use of its owner, Dan Dillinger. Each is a personal app: used by one person, Dan, on his own computers with his own Google account. They are not offered to the public, have no sign-up and no other users. Contact: apps@dandillinger.com.

## The Google data the apps use

| App | Google data | Permission | What it does with it |
|---|---|---|---|
| Phaseplan | Google Calendar events | `calendar.events` | Creates, updates and cancels the workout events it made, and finds them by a "phaseplan" marker |
| householdai email bots | Gmail messages | `gmail.readonly` | Reads the messages that look like receipts, deliveries, promotions and the like |
| householdai email bots | Gmail labels | `gmail.labels` | Creates the bots' own labels |
| householdai email bots | Gmail changes | `gmail.modify` | Labels, archives and marks as read the messages it handled; marks blocked senders' mail as spam. Never sends or deletes mail |
| householdai email bots | Google Drive | `drive.file` | Creates its own "HouseholdAI" folder and uses only the files it made there |
| householdai email bots | Google Sheets | `spreadsheets` | Writes the bots' lists to their own spreadsheets in that folder |

Each app asks Google only for the permissions in its rows, and uses the data only for what its page describes.

## Where the data is kept

- **Sign-in tokens** stay on Dan's computer: Phaseplan's in the macOS Keychain, the email bots' in a private file.
- **Phaseplan** records the ID of each event it creates, with the workout, in its private code repository.
- **The householdai email bots** keep what they find (store, amount, tracking number, expiry date and the like) in a database on Dan's computer and in their own spreadsheets in Dan's Google Drive.
- **Claude through Anthropic's API:** the email bots send each message's text to Anthropic's API to pull out those details. Under Anthropic's commercial terms, this text is not used to train AI models.
- **Claude Code sessions:** Phaseplan is used from Dan's own Claude Code sessions. Event text read in a session passes through Claude (Anthropic) as part of that session, under Anthropic's terms. Dan's Claude account does not allow his conversations to be used to train AI models. Records of these sessions, which may include that text, are kept on Dan's own computers and in his personal cloud storage.
- **Unsubscribing:** the email bots send an unsubscribe request to the address a sender gave in its own email, and nothing else.
- Doug Fir Ventures LLC runs no server for these apps, and keeps no other copy of Google data.

## Sharing

Google data is not sold, not shared with anyone else, not used for advertising, and not used to train general-purpose AI models.

## Limited Use

The apps' use and transfer of information received from Google APIs adheres to the [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy), including the Limited Use requirements.

## Stopping access and deleting data

Access can be removed at any time at [myaccount.google.com/permissions](https://myaccount.google.com/permissions), which ends each app's use of Google data. Removing an app's sign-in token from Dan's computer deletes the only credential it holds. To ask about or request deletion of any data, write to apps@dandillinger.com.

## Changes

Changes to this policy are posted on this page with a new effective date.

[Terms](/terms/) · [All apps](/)
