# How to Run JARVIS - Phases 1-4 Enhanced

## ✅ Quick Start (3 Options)

### Option 1: Use Original JARVIS (Recommended - Fully Working)
```bash
# Text-only mode (no voice)
python jarvis.py --text-only

# Full voice mode
python jarvis.py

# Or use the new startup script
python start_jarvis_phase_1_4.py
```

### Option 2: Run Integration Demo
```bash
# See all Phase 1-4 features in action
python example_phase_integration.py
```

### Option 3: Run Test Suite
```bash
# Verify all phases are working
python test_phases_1_4.py
```

---

## 🎮 How to Use Each Phase

### Phase 1: Enhanced Personality (Automatic in JARVIS)

The personality engine automatically enhances responses when you use JARVIS.

**Try these queries:**
```
"What's the time?"
"Check system status"
"Find my files"
```

You'll get witty, MCU-style responses!

### Phase 2: Proactive Agent (Manual Start)

```python
# In a Python script:
from jarvis_proactive_agent import ProactiveAgent

agent = ProactiveAgent(voice_callback=print)
agent.start()  # Runs in background

# It will automatically:
# - Remind you for workout at 6 PM
# - Check system health
# - Provide tech news updates (if NEWS_API_KEY set)
```

### Phase 3: Advanced Intelligence (Use via JARVIS)

Ask JARVIS these queries:
```
"Solve x^2 - 16 = 0"
"What's the derivative of x^3?"
"Search for Elon Musk news"
"What's the Planck constant?"
```

### Phase 4: Holographic UI (Optional)

```bash
# 1. Install PyQt5 first
pip install PyQt5

# 2. Enable in config.py
# Set: HOLOGRAM_UI_ENABLED = True

# 3. Run JARVIS
python start_jarvis_phase_1_4.py
```

---

## 🐛 If You Get Errors

### Error: "No module named..."
```bash
# Make sure you're in the virtual environment
source venv/bin/activate

# Install missing packages
pip install -r requirements.txt
```

### Error: "API key expired"
- Cloud keys are not required. Ensure local mode is enabled.

### Error: "jarvis_enhanced_main.py fails"
- ✅ Fixed! Use `start_jarvis_phase_1_4.py` instead
- Or use the original: `python jarvis.py`

---

## 💡 Recommended Workflow

### For Daily Use:
```bash
# Activate environment
cd /Users/rishabhbharadwajr/Desktop/Misc/proj
source venv/bin/activate

# Start JARVIS
python jarvis.py
```

### For Testing New Features:
```bash
# Test all phases
python test_phases_1_4.py

# See integration demo
python example_phase_integration.py
```

### For Development:
```bash
# Test individual phases
python -c "from jarvis_personality_engine import personality_engine; print(personality_engine.generate_witty_response('test', 'Hello', {}))"
```

---

## 🎯 What Works Right Now

✅ **Original JARVIS** - Fully functional  
✅ **Phase 1: Personality** - Working with Gemini  
✅ **Phase 2: Proactive Agent** - Working (manual start)  
✅ **Phase 3: LangChain + Physics** - Working  
✅ **Phase 4: Hologram UI** - Ready (needs PyQt5)  

---

## 📝 Configuration

All settings in `config.py`:

```python
# Phase 1
BANTER_MODE = True
WIT_LEVEL = 'witty'  # formal, witty, sarcastic

# Phase 2
PROACTIVE_MODE = True
WORKOUT_REMINDER_TIME = '18:00'

# Phase 3
ENABLE_PHYSICS_SIMULATIONS = True
ENABLE_WEB_SEARCH = True

# Phase 4
HOLOGRAM_UI_ENABLED = False  # Set True to enable
```

---

## 🚀 Example Session

```bash
$ source venv/bin/activate
$ python jarvis.py

# JARVIS starts...
JARVIS: "Welcome, Mr. Bharadwaj Sir! How may I assist you?"

You: "What's the time?"
JARVIS: "It's 3:45 PM, Sir. Time flies when you're building an empire."

You: "Solve x squared minus 4"
JARVIS: "Solutions: [-2, 2]. Flawless execution, as always, Sir."

You: "Check system status"
JARVIS: "All systems operational, Mr. Bharadwaj. CPU at 45%, Memory at 67%. 
I'm more stable than most relationships."
```

---

## 📚 Additional Resources

- **Full Guide**: `PHASE_1_4_IMPLEMENTATION_GUIDE.md`
- **Summary**: `PHASES_1_4_SUMMARY.md`
- **Fixes Applied**: `FIXES_APPLIED_FINAL.md`
- **Test Results**: Run `python test_phases_1_4.py`

---

## 🎉 You're Ready!

Your JARVIS is MCU-ready with:
- ✅ Wit & Personality
- ✅ Proactive Monitoring
- ✅ Physics Simulations
- ✅ Advanced Intelligence

**Start with:**
```bash
python jarvis.py --text-only
```

Then try voice mode when ready!

**Enjoy your MCU-level AI assistant, Mr. Bharadwaj Sir! 🚀**

