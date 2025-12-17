
VALID_TAGS = ["$if","$elseif","$endif","$onlyIf","$cooldown",
"$getUserVar","$setUserVar","$interactionReply","$customID"]

def validate(code):
    for w in code.split():
        if w.startswith("$") and w not in VALID_TAGS:
            return False
    return True
