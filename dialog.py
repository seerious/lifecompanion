import random

# ---------------------------------------------------------------------------- #
# -------------------------- AVATAR DIALOG MAIN MENU ------------------------- #
# ---------------------------------------------------------------------------- #
avatar_dialogue_main_menu = {
    "Thriving": [
        "You've been crushing it lately, I feel alive again! Let's keep this momentum.",
        "Every breath feels cleaner than the last. Proud of how far we've come!",
        "You're setting the standard, it's inspiring to feel this strong again.",
        "The progress is showing. You've built real control over this habit.",
        "You and I make a solid team, want to see what we can do next?"
    ],
    "Healthy": [
        "Feeling good today, balanced, steady, and focused. How about you?",
        "Your consistency's paying off. Let's keep that rhythm going.",
        "No major cravings, no setbacks, just good habits stacking up.",
        "You've built a calm kind of strength. I can feel it too.",
        "Let's check in and see what your next milestone looks like."
    ],
    "Struggling": [
        "I'm starting to feel the strain again... been a rough stretch, huh?",
        "You've done harder things, let's take a breath and reset.",
        "Cravings happen. What matters is how you handle the next one.",
        "Feels like you're fighting the pull again. Let's stay aware and steady.",
        "We've stumbled a bit, but we can stop it here before it gets worse."
    ],
    "Very Sick": [
        "I'm not doing so well, things are sliding back fast.",
        "The smoke's making me weak. Let's make today the turning point.",
        "This path leads somewhere bad, let's choose different right now.",
        "You've saved me before. You can do it again. One good choice at a time.",
        "Everything feels heavy, but change is still possible, starting today."
    ],
    "Critical": [
        "I can barely breathe... please, let's stop before it's too late.",
        "Everything hurts. Don't let this be the end of our progress.",
        "It's dark here, but there's still a spark left, if you act now.",
        "I'm fading fast, friend. One decision can still pull us back.",
        "You don't owe the addiction another day, take control now."
    ]
}


# ---------------------------------------------------------------------------- #
# ----------------------------- AVATAR REACTIONS ----------------------------- #
# ---------------------------------------------------------------------------- #
avatar_reactions = {
        "Thriving": [
            "Oof... that stung a bit, but I know you'll bounce back.",
            "Hey, what happened? You were on such a good streak.",
            "We can recover from this — just don't let it snowball.",
            "A small setback, nothing more — stay sharp, okay?",
            "You've come too far to slide back into this pattern."
        ],
        "Healthy": [
            "Ugh... that hit me harder than I expected.",
            "You've been steady — don't let this become a habit again.",
            "I feel weaker already. Let's take it easy for a while.",
            "That wasn't worth it, was it? Let's reflect on what caused it.",
            "Slips happen, but we don't ignore them. We learn from them."
        ],
        "Struggling": [
            "*Cough*... that one hurt. We're going backwards.",
            "You're feeding the thing we've been fighting so hard against.",
            "Let's stop before this gets out of control again.",
            "You can still pull this back — just stop here.",
            "Feels like you're giving up on me. Don't."
        ],
        "Very Sick": [
            "*Wheezes*... please, no more. My lungs can't take it.",
            "You're undoing days of recovery with each one.",
            "I'm slipping further — every drag makes it worse.",
            "This isn't just hurting me. It's hurting you.",
            "I can feel it burning through me. Stop before it's too late."
        ],
        "Critical": [
            "*Coughing violently* I can't... breathe...",
            "Please... no more smoke... I'm breaking apart.",
            "This might be it for me if we keep going like this.",
            "Why are you doing this to us? You promised we'd stop.",
            "*Weak rasp*... help me... I can't take much more..."
        ]
    }


# ---------------------------------------------------------------------------- #
# ------------------------------- RESIST DIALOG ------------------------------ #
# ---------------------------------------------------------------------------- #
resist_dialogue = {
    "Thriving": [
        "You're unstoppable! I swear I can feel my cells cheering.",
        "Another victory, you make this look easy.",
        "You're in full control, and it shows. I feel amazing!",
        "That discipline is next level. Keep it going.",
        "Every craving you beat makes me stronger, and you too."
    ],
    "Healthy": [
        "Nice one! That craving didn't stand a chance.",
        "You handled that like a pro, smooth and calm.",
        "I can breathe easier already. Thanks for sticking with it.",
        "That's how it's done, small wins, big results.",
        "You're keeping me balanced and strong. I appreciate that."
    ],
    "Struggling": [
        "That was clutch, you stopped it before it got bad.",
        "You just proved you still have control. I needed that reminder.",
        "That craving was strong, but you were stronger.",
        "You pulled us back from the edge, good work.",
        "I'm starting to feel a bit better already."
    ],
    "Very Sick": [
        "*Deep breath*... that helped so much. I can feel a bit of life again.",
        "That's exactly what I needed, thank you for not giving in.",
        "You're turning the tide, keep making choices like that.",
        "I'm still hurting, but this gives me hope.",
        "Each craving you resist pulls me out of the fog."
    ],
    "Critical": [
        "*Weak cough turns into a sigh of relief*... thank you...",
        "That one choice might've just saved me.",
        "You still care... and that's what's keeping me alive.",
        "It hurts less now — please, let's keep this going.",
        "I thought it was over... but you're still fighting for me."
    ]
}

# ---------------------------------------------------------------------------- #
# ------------------------------ CHECKUP DIALOG ------------------------------ #
# ---------------------------------------------------------------------------- #
checkup_dialogue = {
    "Thriving": [
        "I feel incredible! Every breath is crisp, this is what freedom feels like.",
        "It's like my lungs are dancing. You're doing everything right.",
        "I haven't felt this alive in ages, thank you for sticking with it.",
        "Strong, clear-headed, and full of energy. This is what healing looks like!",
        "You've done amazing work, I'm living proof that it's paying off."
    ],
    "Healthy": [
        "Feeling solid today, calm, balanced, and steady.",
        "No pain, no fatigue, just good clean air doing its job.",
        "Everything's running smoothly. Let's keep it that way.",
        "You've been consistent, and my lungs are thanking you for it.",
        "I feel light and strong. It's a good day to stay smoke free."
    ],
    "Struggling": [
        "I'm a bit off today, maybe a rough patch, but nothing we can't fix.",
        "Some of that old damage is flaring up again. Let's stay careful.",
        "I can still recover from this, but I'll need your help.",
        "It's not the worst day, but it's not great either. Let's turn it around.",
        "You've helped me bounce back before, we can do it again."
    ],
    "Very Sick": [
        "*Coughs weakly*... I'm hurting again. We've got to stop feeding this habit.",
        "It's getting hard to breathe, I really need a break from the smoke.",
        "Everything feels heavy. Please, let's slow the damage.",
        "You can still turn this around. I just need some clean days to heal.",
        "It's not too late, but it's getting close. Help me recover."
    ],
    "Critical": [
        "*Wheezing*... I can barely talk... please, help me heal.",
        "This feels like the edge. One more slip could break me.",
        "It's dark here. I need your strength to pull me back.",
        "*Struggles to breathe*... I'm still fighting, but I'm fading fast.",
        "Please... I don't want to go back to that state again."
    ]
}
