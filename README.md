
# 🎮 Discord XP System Bot

A simple Discord bot that awards XP to users when they send messages and provides commands to check XP, view others' XP, and see the top 5 leaderboard.
The bot uses a JSON file to store XP data and supports cooldowns to prevent spamming for XP.

---

## 🧩 Features

✅ Gain random XP (5–15) when sending messages (with cooldown).
✅ View your own XP and level using `!xp`.
✅ Check someone else’s XP using `!xpof @user`.
✅ See the top 5 leaderboard using `!leaderboard`.
✅ XP data is saved in `xp_data.json` so progress is never lost.

---

## 📁 Project Structure

```
📂 discord-xp-bot
├── .env
├── main.py
├── requirements.txt
├── xp_data.json
└── cogs
    └── xp_system.py
```

---

## ⚙️ Setup Instructions

### 1. Clone or Download the Repository

```bash
git clone https://github.com/m-usman-k/xpsystem-bot
cd xpsystem-bot
```

### 2. Create and Activate a Virtual Environment *(optional but recommended)*

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

Make sure you have Python 3.8+ installed, then run:

```bash
pip install -r requirements.txt
```

### 4. Set Up the `.env` File

Create a `.env` file in the root directory and add your bot token:

```env
BOT_TOKEN=YOUR_DISCORD_BOT_TOKEN_HERE
```

---

## 🚀 Running the Bot

Once everything is set up, run the bot using:

```bash
python main.py
```

If the setup is correct, you should see:

```
Logged in as <your-bot-name>
XP Extension loaded
```

---

## 💬 Commands

| Command          | Description                                   |
| ---------------- | --------------------------------------------- |
| `!xp`          | Shows your current XP and level.              |
| `!xpof @user`  | Shows the XP and level of the mentioned user. |
| `!leaderboard` | Displays the top 5 users with the highest XP. |

---

## 🧠 How It Works

- Every time a user sends a message, they earn a random amount of XP between **5 and 15**.
- XP gain has a **30-second cooldown** to prevent farming.
- Every **100 XP = 1 level**.
- XP data is stored in `xp_data.json` and is automatically updated when users gain XP.

---

## 🧾 Example `.env` File

```
BOT_TOKEN=Mjk4Nz...yourtoken...NTI0
```

---

## 📦 Requirements

```
discord
python-dotenv
```

Install them all at once using:

```bash
pip install -r requirements.txt
```

---

## 📚 Notes

- The bot uses **discord.py** with **Cogs** for modular command organization.
- Ensure that **Message Content Intent** and **Server Members Intent** are enabled in your Discord Developer Portal for your bot.
- You can adjust XP rewards and cooldown by modifying:
  ```python
  COUNTDOWN = 30  # Cooldown time in seconds
  gained = randint(5, 15)  # Random XP gain range
  ```

---

## 💖 Contributing

Pull requests and improvements are welcome!
If you find bugs or have ideas for new features (like rank roles or XP reset), feel free to open an issue.

---

## 🪪 License

This project is open-source and free to use for personal or educational purposes.
