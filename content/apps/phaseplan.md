# Phaseplan

**Tags**

- **Personal:** A personal app is built for and used by one person, its owner, Dan Dillinger, on his own computers with his own accounts. It is not offered to the public, has no sign-up and no other users.
- **Noncommercial:** A noncommercial app is not sold, has no paid tier, shows no advertising, and does not sell or share anyone's data.

Built by Doug Fir Ventures LLC for the personal use of its owner, Dan Dillinger. Not available to the public.

## What it is

Phaseplan is Dan's training planner: command-line scripts on his computer that plan his workouts and put them on his Google Calendar.

## What it is used for

- **Scheduling workouts:** each planned training session placed on the calendar as an all-day event with its details and location
- **Keeping the calendar current:** moving or cancelling those events when the training plan changes
- **Checking for drift:** comparing the calendar with the workout schedule on the training watch

## The Google data it uses

- **Google Calendar events** (permission: `calendar.events`): it creates, updates and cancels the workout events it made, and finds them again by a "phaseplan" marker in each event. It does not change any other event.

It uses no other Google data.

## Other services it works with

- **Garmin Connect:** it puts the same planned workouts on Dan's Garmin calendar, so his watch offers them, and reads that calendar back to check that the two match.
- **intervals.icu:** it reads Dan's completed activities and wellness data to track his training and plan the next workouts.

No Google Calendar data is sent to either service. Both get the workouts from Phaseplan's own plan; the check that the calendars match runs on Dan's computer.

## Where the data goes

- The scripts run only on Dan's computer, when he runs them or asks for them in his own Claude Code sessions. Event details read in a session pass through Claude (Anthropic) as part of that session; Dan's Claude account does not allow his conversations to be used to train AI models.
- Its sign-in is kept in the macOS Keychain on Dan's computer. The ID of each event it creates is recorded with the workout in Phaseplan's private code repository.
- Nothing is sold, shared with anyone else, or used for advertising.

## Stopping it

Remove its access at any time at [myaccount.google.com/permissions](https://myaccount.google.com/permissions).

[Privacy policy](/privacy/) · [Terms](/terms/) · [All apps](/)
