# gtasks MCP

**Tags**

- **Personal:** A personal app is built for and used by one person, its owner, Dan Dillinger, on his own computers with his own accounts. It is not offered to the public, has no sign-up and no other users.
- **Noncommercial:** A noncommercial app is not sold, has no paid tier, shows no advertising, and does not sell or share anyone's data.
- **Open source:** An open-source app's source code is public on GitHub, linked from its page, under the license named there.

Built by Doug Fir Ventures LLC for the personal use of its owner, Dan Dillinger. Not available to the public.

## What it is

gtasks MCP is a small program on Dan's computer that lets his Claude Code sessions read and update his Google Tasks. It is the open-source [gtasks-mcp](https://github.com/zcaceres/gtasks-mcp) by Zach Caceres (MIT license), run locally with small changes for keeping its sign-in current.

## What it is used for

- **Nonprofit board service:** board action items, follow-ups from board email, event and committee deadlines
- **Household management:** home maintenance coming due, seasonal chores, and follow-ups from household email
- **Family academics and sports:** school and activity action items, payment deadlines, meetings

## The Google data it uses

- **Google Tasks** (permission: `tasks`): it lists Dan's task lists and tasks, searches them, and creates, updates, completes and occasionally deletes tasks. Each change is shown to Dan before it is made.

It uses no other Google data.

## Where the data goes

- Tasks are read and changed only during Dan's own Claude Code sessions, on his own computers, when he asks.
- Task text read in a session passes through Claude (Anthropic) as part of that session. Dan's Claude account does not allow his conversations to be used to train AI models.
- The app itself stores only its sign-in token, on Dan's computer.
- Nothing is sold, shared with anyone else, or used for advertising.

## Stopping it

Remove its access at any time at [myaccount.google.com/permissions](https://myaccount.google.com/permissions).

[Privacy policy](/privacy/) · [Terms](/terms/) · [All apps](/)
