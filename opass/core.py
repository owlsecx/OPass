from __future__ import annotations

from typing import List, Optional, Tuple
import secrets
import string

from .config import OGenConfig, _CFG

# ═══════════════════════════════════════════════════════════════
# Core engine — charsets & generators
# ═══════════════════════════════════════════════════════════════


AMBIGUOUS = frozenset("l1IoO0")

# Extended EFF large word list (500 words, 4-8 chars, varied syllables)
_WORDS: Tuple[str, ...] = (
    "abbey","abbot","abide","abode","abort","above","abrupt","absent",
    "abyss","acres","acrid","acted","acorn","acute","adage","adapt",
    "adept","adorn","adult","aegis","after","agave","agate","aghast",
    "agile","aging","aglow","agony","agree","ahead","aided","aisle",
    "alarm","album","alert","algae","alike","align","alley","allot",
    "allow","alloy","aloft","alone","along","aloof","aloud","altar",
    "amber","amble","amend","amiss","ample","amuse","angel","anger",
    "angle","angry","annex","annoy","antic","anvil","aorta","apron",
    "aptly","arbor","ardor","arena","argon","aroma","arose","array",
    "arrow","arson","ashen","aspen","asset","atlas","atoll","atone",
    "attic","audit","augur","avail","avian","avid","avoid","awake",
    "award","aware","awful","azure","badge","badly","baker","barge",
    "baron","basic","basil","basin","batch","baton","bayou","beach",
    "began","beige","being","below","bench","birch","bison","black",
    "blade","blame","bland","blank","blast","blaze","bleak","bleed",
    "blend","blink","bliss","block","blond","bloom","blown","blunt",
    "blurb","boggy","bolts","bonus","boost","booth","bound","boxer",
    "braid","brand","brash","brawn","bread","breed","breve","briar",
    "bride","brine","bring","brink","brisk","broth","brunt","brush",
    "brute","budge","buggy","bulge","bulk","bully","bumpy","buoy",
    "cabin","cache","camel","canal","candy","cargo","carol","cedar",
    "chalk","chant","chaos","chasm","cheap","cheer","chess","chime",
    "chimp","choir","chord","churn","civic","civil","clamp","clang",
    "clank","clash","clasp","clave","clean","clear","cleft","clerk",
    "cliff","cling","cloak","clock","clone","cloud","clout","clown",
    "clump","comet","comic","comma","concur","condo","conga","coral",
    "couch","could","count","covet","cozy","craft","crank","crash",
    "crawl","creak","creek","crest","crimp","crisp","cross","crowd",
    "crown","crude","cruel","crumb","crust","cubic","curly","curry",
    "cycle","daily","dally","dance","daunt","decoy","delta","depot",
    "depth","derby","digit","disco","dodge","dogma","dolce","drift",
    "drive","drone","drool","droop","drove","duchy","dusky","dwarf",
    "dwell","eagle","ebony","edict","eight","eject","elbow","elder",
    "elite","ember","emote","empty","enact","epoch","equip","erupt",
    "essay","ethos","evade","event","evict","evoke","exact","excel",
    "exert","exile","extra","exult","fable","facet","fault","feast",
    "fetch","fiber","field","fiery","fifth","finch","fjord","flame",
    "flare","flask","flair","flick","fling","flint","flock","floor",
    "flour","flout","fluid","flush","flute","focal","foray","forge",
    "forte","found","frail","frame","frank","fraud","freak","fresh",
    "frill","frisk","front","frost","froth","froze","frugal","fungi",
    "futon","gable","gamma","gecko","giant","gland","glare","glaze",
    "gleam","glean","glide","globe","gloom","gloss","glyph","gnome",
    "gorge","gouge","grace","graft","grain","grand","graph","grasp",
    "gravel","great","greed","grief","grill","grind","groan","grope",
    "grove","growl","gruel","gruff","guile","guise","gulch","gully",
    "gusto","haste","haven","hazel","hedge","heist","helix","heron",
    "hoist","holly","homer","honey","hornet","humid","hutch","hyena",
    "ideal","igloo","image","imbue","incur","inept","inert","infer",
    "ingot","inlet","inset","inter","intro","ionic","irate","irony",
    "joust","joule","judge","jumbo","juror","karma","ketch","khaki",
    "kinky","knave","kneel","knelt","knoll","known","kudos","lance",
    "latch","later","lathe","latte","layer","leach","ledge","lemur",
    "level","limit","linen","liner","liver","llama","local","lodge",
    "login","lofty","logic","lower","lucid","lunar","lusty","lymph",
    "macro","magic","major","manor","maple","march","marsh","mango",
    "match","merit","metal","milky","mimic","mirth","mixed","mocha",
    "modal","model","monks","moose","moped","moral","mossy","motif",
    "moult","mount","mural","nabbed","naive","naval","nerve","nexus",
    "niche","noble","nodus","nomad","north","notch","noted","nymph",
    "niche","octet","onset","optic","order","otter","ovoid","oxide",
    "ozone","paint","panel","parka","paste","patch","pavid","pearl",
    "pilot","pixel","pixel","pivot","pixel","plaid","plank","plasm",
    "plaza","plumb","plume","plump","plunge","poker","polka","polyp",
    "ported","pouch","prism","probe","prone","proof","prose","proud",
    "prowl","prude","prune","psalm","pulp","purge","pygmy","quaff",
    "qualm","quart","quash","quell","quest","queue","quill","quirk",
    "quota","quote","rabbi","rabid","radar","radix","radon","rainy",
    "rajah","rally","raven","realm","rebel","recap","relax","remix",
    "repel","resin","retro","rivet","robot","rocky","rogue","roost",
    "rough","round","royal","rugby","ruled","rumor","rusty","salve",
    "salvo","sandy","sauna","scald","scalp","scant","scamp","scone",
    "scope","score","scour","scout","scram","scrap","scrub","serum",
    "sigma","sinew","sixth","skimp","skunk","slash","slave","sleek",
    "sleet","slick","slide","slime","slimy","slope","sloth","slump",
    "slunk","smack","small","smash","smear","smelt","smoke","smolt",
    "snack","snail","snaky","snare","snarl","snort","solar","solid",
    "solve","spade","spark","spasm","spawn","spear","speck","spice",
    "spill","spine","splat","split","spoke","spook","spout","spree",
    "sprig","spunk","squad","squat","squid","stain","stale","stall",
    "stamp","stark","start","stash","steam","steep","steer","stern",
    "stick","stiff","still","stock","stoic","stone","stood","stork",
    "storm","story","stout","strap","straw","stray","strip","strum",
    "strut","stung","stunk","stunt","suave","sugar","suite","sulky",
    "sumac","sushi","swamp","swarm","swath","sweep","swept","swerve",
    "swift","swirl","swoop","syrup","tabby","tapir","taunt","tawny",
    "tense","tepid","terse","their","theme","thick","thief","thong",
    "thorn","those","three","threw","thump","tiara","timid","titan",
    "tonal","topaz","torso","toxic","trace","track","trait","tramp",
    "trawl","trend","triad","trial","tribe","tried","trout","truce",
    "trunk","truss","tryst","tunic","tutor","tweed","twill","twist",
    "tying","ultra","umbra","umber","uncle","unify","union","unite",
    "until","upper","upset","usher","utmost","vapid","vapour","vault",
    "vigor","viola","viral","visor","vivid","vocab","voice","vouch",
    "vowed","wafer","waltz","watch","water","wedge","weigh","weird",
    "whack","whale","wharf","wheat","which","while","whirl","whisk",
    "wider","windy","witch","witty","women","woven","wrath","wrist",
    "wrong","yacht","yearn","yield","yokel","young","yours","yukon",
    "zesty","zonal","zones","zooms",
)


def build_charset(cfg: OGenConfig) -> str:
    """Return the active character pool based on config."""
    if cfg.hex_mode:
        return string.digits + "abcdef"
    pool = ""
    if cfg.use_lower:   pool += string.ascii_lowercase
    if cfg.use_upper:   pool += string.ascii_uppercase
    if cfg.use_digits:  pool += string.digits
    if cfg.use_symbols: pool += string.punctuation
    if cfg.easy_read:
        pool = "".join(c for c in pool if c not in AMBIGUOUS)
    return pool


def _sub_pools(cfg: OGenConfig) -> List[str]:
    """Return non-empty per-category pools respecting easy_read."""
    if cfg.hex_mode:
        return [string.digits + "abcdef"]
    exclude = AMBIGUOUS if cfg.easy_read else frozenset()
    pools: List[str] = []
    for chars in (
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        string.punctuation,
    ):
        flags = (cfg.use_lower, cfg.use_upper,
                 cfg.use_digits, cfg.use_symbols)
        idx   = (string.ascii_lowercase, string.ascii_uppercase,
                 string.digits, string.punctuation).index(chars)
        if flags[idx]:
            sub = "".join(c for c in chars if c not in exclude)
            if sub:
                pools.append(sub)
    return pools


def generate_password(length: int, pool: str,
                      cfg: Optional[OGenConfig] = None) -> str:
    """Cryptographically secure password with guaranteed charset coverage."""
    if not pool:
        raise ValueError("Empty character pool — enable at least one charset.")
    cfg = cfg or _CFG

    sub_pools = _sub_pools(cfg)
    # One guaranteed character from each enabled category (charset coverage).
    guaranteed: List[str] = [secrets.choice(sp) for sp in sub_pools]

    if len(guaranteed) > length:
        # More categories than length — only pick what fits
        secrets.SystemRandom().shuffle(guaranteed)
        guaranteed = guaranteed[:length]

    remaining = length - len(guaranteed)
    chars     = guaranteed + [secrets.choice(pool) for _ in range(remaining)]

    # Fisher-Yates via secrets
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]

    return "".join(chars)


def generate_passphrase(word_count: int = 4,
                        separator: str = "-",
                        capitalize: bool = False) -> str:
    """EFF-style diceware passphrase from the built-in word list."""
    words = [secrets.choice(_WORDS) for _ in range(word_count)]
    if capitalize:
        words = [w.capitalize() for w in words]
    return separator.join(words)


def generate_pin(length: int = 6) -> str:
    """Cryptographically secure numeric PIN (no leading-zero issues)."""
    return "".join(str(secrets.randbelow(10)) for _ in range(length))


# ── Pronounceable (phonetic) generator — v2.0 ─────────────────
_CONSONANTS = "bcdfghjklmnpqrstvwxyz"
_VOWELS = "aeiou"


def generate_pronounceable(length: int = 12, add_digits: bool = True,
                           add_symbol: bool = True) -> Tuple[str, float]:
    """
    Cryptographically secure, easy-to-say password built from consonant/vowel
    syllables. Returns (password, true_entropy_bits) computed from the real pool
    at each position. A trailing digit and symbol are added for charset coverage.
    """
    import math
    length = max(4, length)
    out: List[str] = []
    bits = 0.0
    reserve = (1 if add_digits else 0) + (1 if add_symbol else 0)
    body_len = max(2, length - reserve)
    for i in range(body_len):
        pool = _CONSONANTS if i % 2 == 0 else _VOWELS
        ch = secrets.choice(pool)
        bits += math.log2(len(pool))
        if secrets.randbelow(4) == 0:
            ch = ch.upper()
            bits += 1
        out.append(ch)
    if add_digits:
        out.insert(secrets.randbelow(len(out) + 1), str(secrets.randbelow(10)))
        bits += math.log2(10)
    if add_symbol:
        sym = "!@#$%^&*-_=+?"
        out.insert(secrets.randbelow(len(out) + 1), secrets.choice(sym))
        bits += math.log2(len(sym))
    return "".join(out), round(bits, 1)


# ── Pattern / template generator — v2.0 ───────────────────────
_PATTERN_POOLS = {
    "A": string.ascii_uppercase,
    "a": string.ascii_lowercase,
    "#": string.digits,
    "d": string.digits,
    "!": string.punctuation,
    "s": string.punctuation,
    "?": string.ascii_letters + string.digits + string.punctuation,
    "c": _CONSONANTS,
    "v": _VOWELS,
    "C": _CONSONANTS.upper(),
    "V": _VOWELS.upper(),
    "x": "0123456789abcdef",
    "X": "0123456789ABCDEF",
}


def generate_pattern(pattern: str) -> Tuple[str, float]:
    """
    Build a password from a template. Returns (password, true_entropy_bits).
    Tokens: A a #/d !/s ? c v C V x X.  Backslash escapes the next char literal.
    """
    import math
    if not pattern:
        raise ValueError("Empty pattern.")
    out: List[str] = []
    bits = 0.0
    i = 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == "\\" and i + 1 < len(pattern):
            out.append(pattern[i + 1])
            i += 2
            continue
        pool = _PATTERN_POOLS.get(ch)
        if pool:
            out.append(secrets.choice(pool))
            bits += math.log2(len(pool))
        else:
            out.append(ch)
        i += 1
    return "".join(out), round(bits, 1)
