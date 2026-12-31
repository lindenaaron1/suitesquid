## What it is

A small add-on file, `sales-suite.mcpb`, that connects Sales Suite to Claude Desktop, the Claude app for your computer. It is optional. Sales Suite works fully without it.

## Why you would want it

Without it, Claude Desktop can't see or change anything in Sales Suite. With it, you can tell Claude what you want in everyday words, and Claude builds it for you: pages, fields, lists, reminders and reports. For example: "Add a field for the gate code" or "Remind me three days after each estimate."

You don't need this file if you don't use Claude Desktop, or if you'd rather change things yourself in the App Builder. Other AI programs, such as ChatGPT or Gemini, connect without it: see [Build it with your own AI](AI-GUIDE.md).

## How it works

1. You type a request in Claude Desktop.
2. Claude passes it to Sales Suite through the add-on. Sales Suite has to be open.
3. Sales Suite makes the change. If you don't like it, tell Claude to undo it.

**You decide what Claude may see.** In Sales Suite, open **Settings**, **AI connection**:

- **Off:** no AI can use Sales Suite.
- **Build only:** Claude can build and change the program, but sees none of your records through this connection. This is how it starts.
- **Build and records:** Claude can also read, make and change your records. What it reads goes to Anthropic, the company that makes Claude.

In a team, the choices are **Off** and **Records**, and Claude can reach only the records that you can.

## How to set it up

1. Install Sales Suite and Claude Desktop on the same computer, and open both. If your team opens Sales Suite in a browser, you only need Claude Desktop.
2. Download [the connection file](https://github.com/lindenaaron1/sales-suite/releases/latest/download/sales-suite.mcpb).
3. In Claude Desktop, open **Settings**, **Desktop app**. Choose **Manage** beside **Extensions**, then **Advanced settings**, then **Install Extension**, and pick the file.
4. Claude Desktop asks for a `SALES_SUITE_KEY` and a `SALES_SUITE_URL`. If you use Sales Suite alone, leave both empty. In a team, make your key in Sales Suite under **Settings**, **AI connection**. Fill in the address only if your team opens Sales Suite in a browser.
5. Start a new chat and type: **Use sales-suite and list my apps.** If Claude answers "Sales", it works.
