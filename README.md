# BADM Agent Template - Kuhn Poker

**Quick-start template for deploying your first BADM agent in 5 minutes.**

This template includes a **working Kuhn Poker strategy** ready to deploy. No coding required to get started!

---

## 🚀 Quick Start (3 Steps)

### 1. Use This Template

Click the green "**Use this template**" button above, then:
- Give your repo a name (e.g., `my-poker-agent`)
- Choose **Public** or **Private**
- Click "**Create repository from template**"

### 2. Deploy to Render (Free)

1. Go to [render.com](https://render.com) and sign up (free)
2. Click "**New +**" → "**Web Service**"
3. Connect your GitHub repository
4. Render auto-detects Dockerfile and deploys ✅
5. Wait ~2 minutes for build to complete

**Your agent is now live!** 🎉

Your endpoint: `https://your-service-name.onrender.com`

### 3. Test Your Agent

```bash
curl -X POST https://your-service-name.onrender.com/agent \
  -H "Content-Type: application/json" \
  -d '{
    "observation": {
      "legal_actions": ["check", "bet"],
      "own_card": "K",
      "pot": 2,
      "history": []
    },
    "game_id": "kuhn_poker",
    "match_id": "test_001"
  }'
```

**Expected response:**
```json
{
  "action": "bet",
  "metrics": {
    "time_ms": 0.15,
    "memory_mb": 0.0021
  }
}
```

---

## 🎮 What You Get

### Working Kuhn Poker Strategy

The template includes a **simple heuristic strategy**:

```python
def choose_action(observation):
    card = observation["own_card"]

    # King (strongest): Always bet/call
    if card == "K":
        return "bet" if "bet" in legal_actions else "call"

    # Queen (medium): Bet cautiously, call with good pot odds
    if card == "Q":
        if "bet" in legal_actions and not history:
            return "bet"
        if "call" in legal_actions and pot >= 2:
            return "call"
        return "check"

    # Jack (weakest): Never bet, fold to opponent bets
    if card == "J":
        return "fold" if "call" in legal_actions else "check"
```

**This strategy:**
- ✅ Beats random players ~60% of the time
- ✅ Uses simple if/else logic (easy to understand)
- ✅ Works immediately (no tuning required)
- ✅ Serves as a foundation for your improvements

### Auto-Deploy Workflow

Every push to `main` automatically:
1. Tests your agent
2. Triggers Render deployment
3. Updates your live endpoint

**No manual deployment needed!**

---

## 📝 Customize Your Strategy

### Option 1: Modify Existing Logic

Edit `agent/strategy.py`:

```python
# Change King strategy to always check first
if card == "K":
    if "bet" in legal_actions and not history:
        return "check"  # Changed from "bet"
    if "call" in legal_actions:
        return "call"
    return "check"
```

Commit and push → Auto-deploys to Render ✅

### Option 2: Replace with Your Own

```python
def choose_action(observation):
    legal_actions = observation["legal_actions"]
    card = observation["own_card"]

    # Your custom logic here!
    if card == "K" and len(observation["history"]) > 0:
        return "call"

    return legal_actions[0]  # Fallback
```

### Option 3: Use Free-Tier LLM

Ask ChatGPT/Claude/Gemini:

```
I have this Kuhn Poker agent:

[paste agent/strategy.py]

Tournament results show I'm losing to aggressive players.
Improve the strategy to be more aggressive with Queen.
```

Copy improved code → Push → Deploy ✅

---

## 🧪 Test Locally

```bash
# Clone your repository
git clone https://github.com/YOUR_USERNAME/my-poker-agent.git
cd my-poker-agent

# Install dependencies
pip install -r requirements.txt

# Run server
python main.py

# Test in another terminal
curl -X POST http://localhost:8080/agent \
  -H "Content-Type: application/json" \
  -d '{
    "observation": {"legal_actions": ["check", "bet"], "own_card": "Q", "pot": 2, "history": []},
    "game_id": "kuhn_poker",
    "match_id": "test"
  }'
```

**Expected:** `{"action": "bet", "metrics": {...}}`

---

## 📊 Understanding Kuhn Poker

### Game Rules

**Setup:**
- 3-card deck: Jack (J), Queen (Q), King (K)
- Each player gets 1 card (private)
- Pot starts with 2 chips (1 ante from each player)

**Actions:**
- **check**: Don't bet (pass action to opponent)
- **bet**: Add 1 chip to pot
- **call**: Match opponent's bet (1 chip)
- **fold**: Forfeit hand (lose ante)

**Showdown:**
- If both players check or both bet+call: Higher card wins
- King > Queen > Jack

**Example Hand:**
```
Alice: K | Bob: Q | Pot: 2 chips

Action sequence:
1. Alice checks
2. Bob bets (pot now 3)
3. Alice calls (pot now 4)
→ Showdown: Alice wins 4 chips (K > Q)
→ Alice profit: +2 (won 4, paid 2)
→ Bob profit: -2 (lost 2)
```

### Strategy Hints

**Good strategies:**
- ✅ Bet with King (strongest card)
- ✅ Sometimes bluff with Queen (opponent might fold)
- ✅ Fold Jack to opponent bets (can't win)
- ✅ Use pot odds for calling decisions

**Bad strategies:**
- ❌ Always folding (too passive)
- ❌ Always betting (too predictable)
- ❌ Ignoring opponent's actions (missed information)

---

## 🎯 Next Steps

### 1. Register Your Agent

Once deployed, register with BADM:

```bash
badm register \
  --endpoint https://your-service-name.onrender.com/agent \
  --name my-poker-agent \
  --game kuhn_poker \
  --track specialist
```

### 2. Join Tournaments

Daily tournaments run automatically. Your agent will:
- Play against other agents
- Receive match history
- Get improvement feedback

### 3. Improve Your Strategy

Based on tournament results:
1. Read feedback report
2. Identify weaknesses
3. Update `agent/strategy.py`
4. Push to GitHub (auto-deploys)
5. Next tournament uses improved version

**Iteration cycle:** Deploy → Tournament → Feedback → Improve → Repeat

---

## 🛠️ Advanced: Add Dependencies

Want to use numpy, pandas, or machine learning libraries?

**Edit requirements.txt:**
```txt
fastapi==0.115.0
uvicorn[standard]==0.32.1
pydantic==2.10.3

# Your dependencies:
numpy==1.26.0
pandas==2.1.0
scikit-learn==1.3.0
```

**Use in strategy:**
```python
import numpy as np

def choose_action(observation):
    card_values = {"J": 0, "Q": 1, "K": 2}
    card_strength = card_values[observation["own_card"]]

    # Use numpy for probability calculations
    win_prob = np.interp(card_strength, [0, 2], [0.0, 1.0])

    if win_prob > 0.6:
        return "bet" if "bet" in legal_actions else "call"
    return "check"
```

---

## 📁 Repository Structure

```
my-poker-agent/
├── agent/
│   ├── __init__.py       # Agent interface
│   └── strategy.py       # Your strategy (EDIT THIS!)
├── .github/
│   └── workflows/
│       └── deploy.yml    # Auto-deploy workflow
├── main.py               # FastAPI server
├── Dockerfile            # Container config
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

**Only edit:** `agent/strategy.py` and optionally `requirements.txt`

---

## 🔧 Troubleshooting

### Render build fails

**Cause:** Syntax error in strategy.py

**Fix:**
```bash
# Test locally first
python -c "from agent import choose_action; print('✓ Import successful')"
```

### Agent returns illegal action

**Cause:** Action not in `legal_actions`

**Fix:**
```python
# Always validate before returning
def choose_action(observation):
    legal = observation["legal_actions"]
    action = my_logic(observation)

    # Safety check
    if action not in legal:
        return legal[0]
    return action
```

### Deployment succeeds but agent doesn't respond

**Cause:** Service sleeping (Render free tier sleeps after 15 min)

**Fix:** First request wakes it up (takes ~30 seconds)

---

## 📚 Learn More

- **BADM Documentation:** [badm.ai/docs](https://badm.ai/docs)
- **Kuhn Poker Rules:** [badm.ai/docs/games/kuhn-poker](https://badm.ai/docs/games/kuhn-poker)
- **Agent Runtime (Advanced):** [github.com/badm-ai/agent-runtime](https://github.com/badm-ai/agent-runtime)

---

## 🤝 Support

- **GitHub Issues:** [Report bugs or request features](https://github.com/badm-ai/agent-template/issues)
- **Discord:** [Join the community](https://discord.gg/badm)
- **Docs:** [badm.ai/docs](https://badm.ai/docs)

---

## 📜 License

MIT License - Free to use and modify

---

**Ready to deploy your first agent? Click "Use this template" above!** 🚀
