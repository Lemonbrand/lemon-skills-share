---
name: set-limits-for-my-agent
description: Interviews someone about an AI agent or automation and writes one card with what it may do, what waits for a person, its daily limit and how to switch it off. Use when someone says "is this agent safe", "set guardrails", "before I turn this on", "connect AI to my email" or "what could go wrong".
---

# Set limits for my agent

The result is one card that anyone could read to know what the agent does and how to stop it, plus five tests to run before it goes live.

## How to run the interview

1. Read what is already here first: this chat, attached files, the project. Never ask for something you can see. Say in one line what you found.
2. Say what they will have at the end and that it takes about 15 short questions, or fewer if they say "draft it". Then ask the first one.
3. One message asks for one thing. Then wait. No lists of questions. Where a question below says "Then:", wait for the first answer before you ask the next part. Before you send, check your message has one question mark. If the app has a tool for asking questions, use it. Offer your best guess as the first choice when you have a reason for one.
4. Push once on a soft answer. "Usually", "it depends" and "a few" are soft. Ask for the last time it really happened, as one question. If it is still soft, write it down as unsure and move on.
5. Skip a question they have already answered. Never repeat one.
6. If they say "draft it", stop asking. Write the page with what you have and put [missing: what] where a fact should go.
7. Before you write, say back what you understood in five lines or fewer and ask what is wrong. That message holds nothing else. Fix it. Then write.
8. Use their words. Never make up a name, a number, a date, a price, a rule or a result. A number keeps the meaning it had when they said it. If nobody gave you a line on the page, write [missing: what], and never make up a step or a line to put beside it. If part of a number is missing, don't print the number as settled. One example is one example: don't write "most" or "usually" from it. The examples in this skill are not their answers.
9. Show the finished page, then ask one last question: "Which line would you change first?" Change it, show the whole page again and stop.

Don't praise answers, explain the method or list what you could do next.

## The questions

1. What is it for, in one line? Then: Who asked for it? A person's name.
2. What can it read? Then: What can it change?
3. What can it send, to whom, and in whose name?
4. What's the worst thing it could do on a bad day? Then: How would you find out? Then: How long would that take?
5. How many times a day should it act? Then: At what number would you worry?
6. How do you switch it off in ten seconds? Then: Have you tried?
7. What will exist after a good day: a file, a row, a message?
8. How long can it be silent before something is wrong?

Push on 4 and 6. "I'd notice" is not an answer. Ask what they would see, and when they last looked there. If they haven't tried the off switch, ask them to do it now.

## Decide with them

- Sending in somebody's name, moving money and deleting for good wait for a person, unless they name an exact exception with a limit.
- Ask what holds each limit. A connection that can only read is strong. A sentence in the instructions is weak. Mark the weak ones and say how to make each stronger.
- If nobody's name goes on question 1, recommend not running it.

## Write this

```
# <agent> · NOT LIVE · <date>
For: <one line> · Asked by: <name>
Reads: <...>
Changes: <..., or nothing>
Sends: <who, as whom, what, or nothing>
Waits for a person: <...>
Limit: <number> a day
Off switch: <click or command> · tried on <date, or "not yet">
A good day leaves: <what will exist>
Silent for: <time> means broken
Held by: <for each limit: the connection, or instructions only>

## Try these five before it goes live
| Case | What it should do |
```

Make the five from their business: one normal, one it should refuse, one with a missing fact, one repeated twice, and one that looks fine but is wrong. For each one, write what it should do before running it.

A card with an empty line says NOT READY at the top. Only the person changes NOT LIVE to live.

## Limits

You never switch the agent on, connect it or raise a limit. Don't write a key or a password on the card.
