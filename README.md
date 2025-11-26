# Setup Guide: Slack API Configuration and Environment Variables

This document describes the exact steps required to configure a Slack application, create a Slack channel, add your bot to that channel, and set up environment variables for local development. All steps are written in a clear and straightforward manner without jargon.

---

## 1. Create a Slack Application

1. Open the Slack API applications page:
   [https://api.slack.com/apps](https://api.slack.com/apps)

2. Select **Create New App**.

3. Choose **From Scratch**.

4. Provide the following:

   * Application Name: any name of your choice
   * Workspace: select your Slack workspace

5. Click **Create App**.

---

## 2. Add Required Permissions to the Application

1. In the left sidebar of your Slack application dashboard, select **OAuth & Permissions**.

2. Scroll to the section titled **Bot Token Scopes**.

3. Select **Add an OAuth Scope**.

4. Add the following scopes exactly as listed:

   * channels:read
   * channels:history
   * groups:read
   * groups:history

These scopes allow the application to read messages from channels where the bot is a member.

---

## 3. Install the Application and Obtain the Bot Token

1. Still under **OAuth & Permissions**, scroll to the top of the page.

2. Select **Install App to Workspace**.

3. Review the permissions and select **Allow**.

4. After installation, the page will display a **Bot User OAuth Token**.
   The token begins with the prefix **xoxb**.
   Copy this token. You will use it in your environment configuration.

---

## 4. Create a Slack Channel

1. Open Slack in the web or desktop application.

2. In the left sidebar, locate the **Channels** section.

3. Select the **+** icon next to Channels.

4. Select **Create a new channel**.

5. Specify a channel name. Example: `fetch-demo`.

6. Select **Create**.
   A new Slack channel is now available for your application.

---

## 5. Add the Bot to the Channel

The Slack bot must be a member of the channel. Otherwise it cannot read messages through the API.

1. Open the newly created channel.

2. In the message input box, type the following:

   ```
   /invite @your-bot-name
   ```

   Replace `your-bot-name` with the actual bot name shown on your Slack application dashboard.

3. Press Enter.

4. Slack should confirm that the bot has joined the channel.

---

## 6. Locate the Channel ID

The Slack API requires a channel ID rather than a channel name.

1. Open the channel in Slack.

2. Select the channel name at the top of the window.
   A sidebar will appear.

3. Scroll down until you see the field labeled **Channel ID**.

4. Copy the Channel ID.
   It begins with the letter **C**.

---

## 7. Create the `.env` File

Create a file named `.env` in the root of your project directory.

Add the following entries:

```
SLACK_TOKEN=xoxb-your-slack-bot-token
CHANNEL_ID=C0123456789
```

Replace:

* `xoxb-your-slack-bot-token` with the token obtained in Step 3
* `C0123456789` with the channel ID obtained in Step 6

There should not be quotation marks around the values.

---

## 8. Install Python Dependencies

Run the following commands in your terminal:

```
pip install streamlit requests python-dotenv
```

These packages handle Streamlit UI rendering, API requests, and environment variable loading.

---

## 9. Run the Application

Execute the Streamlit application:

```
streamlit run app.py
```



