# householdai email bots

**Tags**

- **Personal:** A personal app is built for and used by one person, its owner, Dan Dillinger, on his own computers with his own accounts. It is not offered to the public, has no sign-up and no other users.
- **Noncommercial:** A noncommercial app is not sold, has no paid tier, shows no advertising, and does not sell or share anyone's data.

Built by Doug Fir Ventures LLC for the personal use of its owner, Dan Dillinger. Not available to the public.

## What it is

The householdai email bots are scripts on Dan's computer that sort his household email once a night: receipts, promotions, package tracking, tickets, loyalty offers, unwanted mailing lists and old inbox mail.

## What it is used for

- **Receipts:** recording each purchase, with its tax category, for Dan's records
- **Packages:** tracking deliveries from the carrier emails
- **Promotions, tickets and loyalty offers:** keeping a list of current deals, events and rewards
- **Unwanted mail:** unsubscribing from senders Dan has blocked, using the unsubscribe link the sender puts in its own email
- **Inbox upkeep:** labeling and archiving the mail the bots have handled, and archiving stale mail from senders Dan has chosen
- **A summary:** keeping these lists in Google Sheets, so Dan can read them anywhere

## The Google data it uses

- **Gmail messages** (permission: `gmail.readonly`): it reads the messages that look like receipts, deliveries, promotions and the like.
- **Gmail labels** (permission: `gmail.labels`): it creates the bots' own labels.
- **Gmail changes** (permission: `gmail.modify`): it labels, archives and marks as read the messages it has handled, and marks blocked senders' mail as spam. It never sends or deletes mail.
- **Google Drive** (permission: `drive.file`): it creates one folder of its own, "HouseholdAI", and uses only the files it made there. It cannot see anything else in Drive.
- **Google Sheets** (permission: `spreadsheets`): it writes the bots' lists to their own spreadsheets in that folder.

It uses no other Google data.

## Where the data goes

- The scripts run only on Dan's computer. What they find is kept in a database on that computer and in the bots' spreadsheets in Dan's own Google Drive.
- To read each message, the bots send its text to Claude (Anthropic) through Anthropic's API, which pulls out the details: store, amount, tracking number, expiry date. Under Anthropic's commercial terms, this text is not used to train AI models.
- Unsubscribing sends a request to the address the sender gave in its own email. Nothing else is sent to the sender.
- Its sign-in is kept on Dan's computer: the app's key in the macOS Keychain, its sign-in token in a private file.
- Nothing is sold, shared with anyone else, or used for advertising.

## Stopping it

Remove its access at any time at [myaccount.google.com/permissions](https://myaccount.google.com/permissions).

[Privacy policy](/privacy/) · [Terms](/terms/) · [All apps](/)
