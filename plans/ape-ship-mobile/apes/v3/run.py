import json, subprocess, sys, urllib.request, concurrent.futures as cf
REF = "/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/apes/v3/ref-ham-chimp.png"
STYLE = ("soft 3D animated companion character, premium plush vinyl toy look, matte clay-like fur, soft studio key light. "
 "Head and shoulders centred, three-quarter view, white space suit collar. Pure solid black background, no gradient, no stars, "
 "no text, no logo. Bold simple silhouette that reads at 24px avatar size. Strong readable facial expression. ")
OTHER = ("Match ONLY the render style, materials and lighting of the reference image. Do NOT copy the reference helmet, species "
 "or face: a different character with a clearly different helmet. No orange light anywhere. " + STYLE + "Character: ")
C = {
 "ham": ("Keep the EXACT same helmet as the reference: the same clear glass bubble dome, white collar ring and the same small glowing "
   "orange helmet light. Replace the chimp with HAM, the crew chief: a big SILVERBACK GORILLA, broad dark face, heavy brow, silver "
   "saddle of fur on the shoulders. Expression: calm, strong, protective leader, steady confident eyes, a slight assured closed-mouth "
   "smile. " + STYLE),
 "forge": OTHER + ("FORGE, the builder: a young CHIMPANZEE, the tool user, with big ears and a light tan face. Helmet: a chunky "
   "industrial hard-shell helmet in matte gunmetal grey with a square welding visor flipped up, side bolts and a short antenna. "
   "Expression: focused and determined, brows knitted, tip of the tongue poking out in concentration."),
 "loop": OTHER + ("LOOP, the marketer: a white-handed GIBBON, the loud singer of the forest, pale cream fur ringing a dark small face. "
   "Helmet: a minimal open-face helmet made of one thin white halo ring with a clear curved face shield, very light and airy. "
   "Expression: joyful, mouth open in a round 'ooo' mid-song, eyes bright, like calling out an announcement."),
 "stock": OTHER + ("STOCK, the merchant: a CAPUCHIN monkey, famous for trading tokens, with a cream-white face and a dark brown cap "
   "of fur on top. Helmet: a cosy quilted white padded helmet like a puffer jacket, with a wide rounded-square clear visor. "
   "Expression: friendly shopkeeper, big toothy welcoming grin, one eye in a playful wink."),
 "tick": OTHER + ("TICK, the operator: a JAPANESE MACAQUE (snow monkey), pink-red face and fluffy grey-brown fur, the calm keeper of "
   "routine. Helmet: a compact matte black helmet with a flat wraparound clear visor and a tiny round dial on the side. Small round "
   "wire glasses. Expression: serene, unflappable, eyes half-lidded and content, tiny calm smile."),
}
def run(name):
    out = subprocess.run(["higgsfield","generate","create","nano_banana_pro","--prompt",C[name],"--image",REF,
        "--aspect_ratio","1:1","--resolution","2k","--wait","--wait-timeout","15m","--json"],
        capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if out.returncode: return name, "ERR "+out.stderr[-400:]
    d = json.loads(out.stdout); job = d[0] if isinstance(d,list) else d
    open(f"gen-{name}.json","w").write(json.dumps(d,indent=1))
    urllib.request.urlretrieve(job["result_url"], f"{name}.png")
    return name, "OK"
names = sys.argv[1:] or list(C)
with cf.ThreadPoolExecutor(5) as ex:
    for n, s in ex.map(run, names): print(n, s, flush=True)
