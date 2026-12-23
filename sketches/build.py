"""Build the labelled analogy sketches.

Each sketch is a drawing fragment (sketches/<name>.svg, 800x460 canvas) plus a
label list below. Two files are written per sketch:
  <out>.svg    desktop: labels around the drawing with dashed leader lines
  <out>-m.svg  phone: numbered badges on the drawing, large legend underneath

Run: python3 sketches/build.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = "Inter, -apple-system, 'Segoe UI', sans-serif"

# label: (term, eq, desc, (lx, ly), [anchors]); desc None = no second line.
# optional 6th item: "stack" puts "= eq" under the term, "nodesc" hides desc;
# both only affect desktop (the phone legend always shows desc).
SKETCHES = {
    "harness": dict(
        out="harness/stable", title="Harness engineering as a horse and cart",
        fg="#2a1a0b", muted="#6a5440", accent="#8a4b14", crop=(100, 405), size=14,
        labels=[
            ("You", "the driver", "you hold the reins", (160, 100), [(160, 136)]),
            ("Feedback loops", "reins", "tests, lints, hooks pull it back", (380, 58), [(380, 128)]),
            ("Context", "blinkers + map", "what it sees, where it's going", (600, 58), [(538, 148), (610, 196)]),
            ("Progress notes", "relay logbook", "where the last session stopped", (725, 146), [(725, 258)], "stack"),
            ("Sandbox", "fenced paddock", "where it can roam safely", (305, 352), [(305, 372)], "nodesc"),
            ("Tools", "cart + implements", "shell, search, browser", (150, 432), [(190, 258)]),
            ("Model", "horse", "all power, no sense of the road", (420, 432), [(420, 270)]),
            ("Harness", "collar + straps", "everything around the model", (660, 432), [(500, 236)]),
        ]),
    "agents": dict(
        out="agents/studio", title="AI agents as a recording studio",
        fg="#0f1b33", muted="#4a5672", accent="#1d4ed8", crop=(74, 345), size=13,
        labels=[
            ("You", "producer", "you write the brief", (95, 52), [(42, 102)]),
            ("Skills", "sheet-music binder", "opened only for this song", (290, 52), [(300, 202)]),
            ("A2A", "band cueing each other", "agents talking to agents", (510, 52), [(520, 120)]),
            ("Memory", "session notes", "what happened last time", (705, 52), [(735, 106)]),
            ("Evals", "playback", "listen before release", (90, 425), [(158, 258)]),
            ("Agent", "session musician", "turns the brief into music", (250, 425), [(368, 210)]),
            ("Tools", "instruments", "what it plays with", (410, 425), [(405, 252)]),
            ("MCP", "standard jack", "any instrument plugs in", (565, 425), [(474, 301)]),
            ("Guardrails", "limiter", "nothing blows the speakers", (722, 425), [(549, 241)]),
        ]),
    "genai": dict(
        out="genai/lab", title="Generative AI as an intern in a lab",
        fg="#0f2421", muted="#4d625e", accent="#0b6b62", crop=(78, 345), size=14,
        labels=[
            ("LLM", "the intern", "read everything, guesses the next word", (200, 52), [(276, 224)]),
            ("Domain LLM", "specialist school", "medical, legal, security", (430, 52), [(314, 180)]),
            ("Embeddings", "coordinates", "similar meanings sit close", (688, 52), [(690, 100)]),
            ("Prompt", "the brief", "what you hand over", (90, 425), [(136, 262)]),
            ("Agent", "intern with tools", "phone, browser, to-do list", (300, 425), [(360, 256)]),
            ("Vector DB", "library index", "finds the nearest meaning", (500, 425), [(565, 300)]),
            ("MLOps", "staying reliable", "once customers are watching", (690, 425), [(705, 300)]),
        ]),
    "vibe": dict(
        out="vibe/workshop", title="Vibe coding as a woodworking workshop",
        fg="#2a0f22", muted="#6a4a60", accent="#a3137f", crop=(92, 345), size=13,
        labels=[
            ("You", "foreman", "describe, then check", (70, 52), [(80, 196)]),
            ("Agent", "apprentice", "fast, tireless, literal", (230, 52), [(270, 196)]),
            ("AGENTS.md", "shop rules", "read every shift", (415, 52), [(420, 100)]),
            ("Skills", "jigs", "for jobs you repeat", (565, 52), [(560, 100)]),
            ("Vibe coding", "no checks", "wobbly, unchecked joints", (708, 52), [(705, 186)]),
            ("Spec", "blueprint", "agree before building", (80, 425), [(128, 262)]),
            ("MCP", "standard battery", "fits every tool", (228, 425), [(312, 280)]),
            ("Tools", "power tools", "what it can use", (392, 425), [(350, 238)]),
            ("Guardrails", "blade guard", "can't touch the blade", (553, 425), [(480, 238)]),
            ("Tests", "measure twice", "then cut once", (718, 425), [(600, 252)]),
        ]),
    "evals": dict(
        out="evals/proving-ground", title="AI evals as a car proving ground",
        fg="#10240f", muted="#4a6047", accent="#1d6a22", crop=(98, 372), size=13,
        labels=[
            ("Rules", "test standard", "written before anyone drives", (92, 52), [(92, 118)]),
            ("Simulated users", "crash-test dummies", "stand in for customers", (300, 52), [(335, 266)], "stack"),
            ("LLM judge", "inspector", "grades what code can't", (520, 52), [(530, 180)]),
            ("Benchmark", "safety rating", "every new model must earn it", (705, 52), [(737, 108)]),
            ("Environment", "closed track", "nothing real at risk", (90, 425), [(120, 352)], "stack"),
            ("Trajectory", "black box", "read it after a crash", (245, 425), [(245, 290)], "stack"),
            ("Agent", "the car", "what's under test", (400, 425), [(300, 300)], "stack"),
            ("Code checks", "sensors", "same answer every run", (555, 425), [(430, 300)], "stack"),
            ("Calibration", "senior engineer", "keeps the inspector honest", (710, 425), [(640, 186)], "stack"),
        ]),
    "jvm-kubectl": dict(
        out="jvm/img/kubectl", title="JVM memory in a container as a kitchen in a building with a fire marshal",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(88, 345), size=13,
        labels=[
            ("Heap", "pantry", "-Xmx sets the shelf size", (95, 52), [(190, 150)]),
            ("OutOfMemoryError", "no more room!", "the JVM itself complains", (310, 52), [(458, 146)], "stack"),
            ("Container limit", "building limit", "counts everything inside", (520, 52), [(680, 150)], "stack"),
            ("OOM killer", "fire marshal", "clears the building, no warning", (710, 52), [(730, 186)], "stack"),
            ("Thread stacks", "cooks' stools", "one per thread", (330, 425), [(440, 300)], "stack"),
            ("Metaspace", "recipe binder", "class metadata", (510, 425), [(548, 282)], "stack"),
            ("Direct buffers", "loading dock", "off-heap I/O memory", (690, 425), [(600, 300)], "stack"),
        ]),
    "jvm-threads": dict(
        out="jvm/img/threads", title="Java threads as cooks sharing a few stoves",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(110, 345), size=13,
        labels=[
            ("Thread", "cook", "one unit of work", (80, 52), [(72, 172)]),
            ("RUNNABLE", "cooking", "has a stove right now", (260, 52), [(268, 228)], "stack"),
            ("Run queue", "waiting for a stove", "ready, no free core", (470, 52), [(482, 172)], "stack"),
            ("Thread pool", "order tickets", "work waiting to be picked up", (660, 52), [(620, 124)], "stack"),
            ("CPU core", "stove", "8 stoves, 200 cooks", (150, 425), [(170, 300)], "stack"),
            ("BLOCKED", "waiting for the tandoor", "one shared lock", (450, 425), [(580, 300)], "stack"),
            ("WAITING", "waiting on a delivery", "I/O or another service", (685, 425), [(750, 300)], "stack"),
        ]),
    "jvm-thread-dumps": dict(
        out="jvm/img/thread-dumps", title="A thread dump as a photo of the whole kitchen",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(90, 350), size=13,
        labels=[
            ("Thread dump", "kitchen photo", "every cook, one instant", (85, 52), [(56, 123)], "stack"),
            ("Root cause", "holder is stuck", "waiting on something else", (250, 52), [(215, 172)], "stack"),
            ("waiting to lock", "queued for the key", "BLOCKED behind the holder", (440, 52), [(410, 172)], "stack"),
            ("parking to wait for", "idle, waiting for a ticket", "usually harmless", (660, 52), [(640, 172)], "stack"),
            ("Slow dependency", "late delivery", "the real culprit", (90, 425), [(80, 316)], "stack"),
            ("locked", "key in hand", "the monitor it holds", (250, 425), [(254, 260)], "stack"),
            ("Monitor", "tandoor", "one cook at a time", (400, 425), [(320, 300)], "stack"),
            ("Stack trace", "cook's card", "what each one is doing", (570, 425), [(445, 258)], "stack"),
        ]),
    "jvm-cpu": dict(
        out="jvm/img/cpu", title="CPU cores as stoves and the threads at each burner",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(110, 345), size=13,
        labels=[
            ("Runaway regex", "stir until it looks right", "on a dish that never will", (130, 52), [(112, 132)], "stack"),
            ("GC threads", "dishwashers", "also use stoves", (330, 52), [(195, 196)], "stack"),
            ("JIT threads", "recipe prep", "compiling hot code", (500, 52), [(305, 222)], "stack"),
            ("top -H", "who's at the burner?", "CPU per thread", (690, 52), [(700, 140)], "stack"),
            ("Hot thread", "never leaves the burner", "100% of one core", (110, 425), [(85, 240)], "stack"),
            ("CPU core", "stove", "a fixed number", (330, 425), [(415, 300)], "stack"),
            ("You", "check first", "before blaming the cook", (560, 425), [(560, 300)], "stack"),
        ]),
    "jvm-heap-dumps": dict(
        out="jvm/img/heap-dumps", title="The heap as a pantry, one room in the building",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(92, 345), size=13,
        labels=[
            ("Heap", "pantry", "just one room", (90, 52), [(60, 120)]),
            ("Objects", "orders on shelves", "everything you allocate", (250, 52), [(150, 164)], "stack"),
            ("Live reference", "a cook holding it", "kept, not collected", (430, 52), [(295, 236)], "stack"),
            ("Off-heap", "rest of the building", "also counts toward memory", (650, 52), [(660, 180)], "stack"),
            ("GC", "dishwasher crew", "clears what nobody holds", (330, 425), [(403, 300)], "stack"),
            ("Thread stacks", "cooks' stations", "one per thread", (470, 425), [(518, 300)], "stack"),
            ("Metaspace", "recipe binder", "class metadata", (600, 425), [(618, 282)], "stack"),
            ("Direct buffers", "loading dock", "I/O memory", (725, 425), [(712, 300)], "stack"),
        ]),
    "jvm-gc": dict(
        out="jvm/img/gc", title="Garbage collection as a dishwasher crew clearing the eden counter",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(100, 345), size=13,
        labels=[
            ('Eden', 'eden counter', 'where new objects land', (90, 52), [(114, 198)], 'stack'),
            ('Promotion', 'moved to the old shelf', 'it survived a few rinses', (300, 52), [(407, 139)], 'stack'),
            ('Old generation', 'old shelf', 'long-lived objects', (520, 52), [(560, 140)], 'stack'),
            ('Full GC', 'stop the kitchen', 'sort the full old shelf', (705, 52), [(700, 150)], 'stack'),
            ('Young GC', 'quick rinse', 'clears eden often and fast', (180, 425), [(262, 290)], 'stack'),
            ('Garbage', 'thrown out', 'most plates, most objects', (360, 425), [(350, 300)], 'stack'),
            ('Stop-the-world', 'everyone freezes', 'app threads paused', (720, 425), [(752, 250)], 'stack'),
        ]),
    "jvm-jfr": dict(
        out="jvm/img/jfr", title="Java Flight Recorder as kitchen CCTV you can rewind",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(95, 345), size=13,
        labels=[
            ('JFR', 'CCTV', 'always recording, low overhead', (90, 52), [(70, 114)], 'stack'),
            ('Events', 'what the camera sees', 'locks, GC, I/O, allocations', (270, 52), [(277, 174)], 'stack'),
            ('Ring buffer', 'last stretch of tape', 'old footage drops off', (480, 52), [(495, 120)], 'stack'),
            ('Thread dump', 'one photo', 'a single instant', (700, 52), [(737, 118)], 'stack'),
            ('JMC / jfr print', 'rewind and watch', 'replay the slow moment', (450, 425), [(600, 252)], 'stack'),
            ('You', 'it was slow at 2:14', 'go to that minute', (660, 425), [(660, 300)], 'stack'),
        ]),
    "jvm-file-descriptors": dict(
        out="jvm/img/file-descriptors", title="File descriptors as order tickets on a rail with fixed hooks",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(82, 345), size=13,
        labels=[
            ('ulimit -n', 'hooks on the rail', 'a fixed number', (96, 52), [(166, 108)], 'stack'),
            ('File descriptor', 'ticket on a hook', 'one per open thing', (290, 52), [(250, 128)], 'stack'),
            ('Leaked FD', 'ticket nobody took down', 'still holds its hook', (490, 52), [(490, 128)], 'stack'),
            ('EMFILE', 'Too many open files', 'no free hook left', (690, 52), [(712, 174)], 'stack'),
            ('Socket', 'customer connection', 'S tickets', (100, 425), [(80, 290)], 'stack'),
            ('Open file', 'file cabinet', 'F tickets', (263, 425), [(263, 300)], 'stack'),
            ('Pipe', 'tube between stations', 'P tickets', (430, 425), [(430, 250)], 'stack'),
        ]),
    "jvm-jetty": dict(
        out="jvm/img/jetty", title="Jetty as a restaurant: host, waiters and cooks",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(100, 345), size=13,
        labels=[
            ('Acceptor', 'host', 'seats new connections', (100, 52), [(148, 196)], 'stack'),
            ('Selector', 'waiter', 'shouts when a table is ready', (300, 52), [(436, 197)], 'stack'),
            ('Request queue', 'tickets stack up', 'waiting for a free cook', (520, 52), [(570, 118)], 'stack'),
            ('qtp threads', 'cooks', 'the only ones doing real work', (720, 52), [(632, 172)], 'stack'),
            ('Timeout', 'customer walks out', 'after waiting too long', (80, 425), [(84, 300)], 'stack'),
            ('Connections', 'tables', 'many more than cooks', (300, 425), [(250, 300)], 'stack'),
            ('Backlog', 'pile of tickets', 'all cooks stuck', (700, 425), [(727, 300)], 'stack'),
        ]),
    "jvm-connection-pool": dict(
        out="jvm/img/connection-pool", title="A connection pool as phone lines to the supplier",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(76, 345), size=13,
        labels=[
            ('Connection pool', 'phone lines', 'a fixed number, say 10', (130, 52), [(200, 98)], 'stack'),
            ('connectionTimeout', '30 s of holding on', 'then give up with an error', (440, 52), [(452, 122)], 'stack'),
            ('Database', 'the supplier', 'at the other end', (700, 52), [(705, 130)], 'stack'),
            ('Connection', 'a line in use', 'pick up, order, hang up', (130, 425), [(158, 250)], 'stack'),
            ('Return', 'hang up', 'the line is free again', (318, 425), [(318, 250)], 'stack'),
            ('Waiting threads', 'cooks waiting for a line', '27 of 37 with no line', (500, 425), [(470, 290)], 'stack'),
        ]),
    "jvm-timeouts": dict(
        out="jvm/img/timeouts", title='No timeout: every cook stuck on hold with the supplier',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(80, 345), size=13,
        labels=[
            ('No timeout', 'hold forever', 'the call never gives up', (110, 52), [(270, 130)], 'stack'),
            ('Hung dependency', 'supplier on hold music', 'answers, but never replies', (705, 52), [(712, 250)], 'stack'),
            ('Thread pool exhausted', 'every cook on hold', 'no one left for other work', (410, 52), [(450, 190)], 'stack'),
            ('Request queue', 'orders piling up', 'waiting for a free cook', (110, 425), [(66, 220)], 'stack'),
            ('Retries', 'more cooks sent', 'same call, more load', (300, 425), [(210, 232)], 'stack'),
            ('Healthy work blocked', 'cold stove', 'dishes that never needed spices', (560, 425), [(624, 250)], 'stack'),
        ]),
    "jvm-timeouts-breaker": dict(
        out="jvm/img/timeouts-breaker", title='Circuit breaker sign and a bulkhead limit on phone lines',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(80, 345), size=13,
        labels=[
            ('Bulkhead', 'only 2 on the phone', "one slow call can't take every cook", (130, 52), [(118, 140)], 'stack'),
            ('Circuit breaker (open)', 'the sign', 'stop calling for a while', (420, 52), [(384, 130)], 'stack'),
            ('Fallback', 'house blend', 'a good-enough answer now', (560, 425), [(625, 300)], 'stack'),
            ('Half-open', 'try again in 1 min', 'one test call, then decide', (660, 52), [(560, 150)], 'stack'),
            ('Other work', 'cooks keep cooking', 'the rest of the kitchen is fine', (390, 425), [(440, 300)], 'stack'),
            ('Failing service', 'supplier asleep', 'the call that keeps failing', (715, 425), [(725, 250)], 'stack'),
        ]),
    "jvm-native-memory": dict(
        out="jvm/img/native-memory", title='Heap pantry versus native storage room, landlord bills the building',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(96, 345), size=13,
        labels=[
            ('Heap (-Xmx)', 'locked pantry', 'has an inventory sheet', (110, 52), [(150, 120)], 'stack'),
            ('Metaspace', 'recipe binders', 'class metadata', (390, 52), [(476, 164)], 'stack'),
            ('Thread stacks', 'apron hooks', '~1 MB per thread', (600, 52), [(586, 140)], 'stack'),
            ('Heap dump', 'inventory sheet', 'only covers the pantry', (110, 425), [(240, 170)], 'stack'),
            ('Direct buffers', 'delivery crates', 'ByteBuffer.allocateDirect', (330, 425), [(380, 300)], 'stack'),
            ('Native malloc', "subcontractor's stuff", 'JNI, libraries, glibc arenas', (530, 425), [(578, 316)], 'stack'),
            ('Container RSS', "landlord's bill", 'the whole building is charged', (715, 425), [(712, 250)], 'stack'),
        ]),
    "jvm-profiling": dict(
        out="jvm/img/profiling", title='Safepoint-biased manager versus a sampling profiler taking photos',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(96, 345), size=13,
        labels=[
            ('Safepoint bias', 'looks up only at the bell', 'misses long loops in between', (110, 52), [(96, 118)], 'stack'),
            ('Hot method', 'chopping onions', 'an hour without a bell', (330, 52), [(320, 226)], 'stack'),
            ('Sampling', 'photo every 10 ms', "no matter what's happening", (530, 52), [(470, 212)], 'stack'),
            ('Flame graph', 'photos per task', 'widest bar = most time', (690, 52), [(700, 140)], 'stack'),
            ('Old profiler', 'the manager', 'only sees what happens at the bell', (110, 425), [(110, 300)], 'stack'),
            ('async-profiler', 'the inspector', 'samples any time, safepoint or not', (490, 425), [(490, 290)], 'stack'),
        ]),
    "jvm-use-method": dict(
        out="jvm/img/use-method", title='USE method: inspector checks utilization, saturation, errors in every room',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(98, 345), size=13,
        labels=[
            ('USE checklist', 'three questions', 'asked of every resource', (360, 52), [(416, 132)], 'stack'),
            ('Utilization', 'how busy?', 'the kitchen is only 30% busy', (130, 52), [(148, 140)], 'stack'),
            ('Saturation', 'trucks queuing', 'work waiting for the resource', (640, 52), [(616, 250)], 'stack'),
            ('Bottleneck', 'the only dock bay', "a resource you weren't watching", (430, 425), [(430, 280)], 'stack'),
            ('Errors', 'stuck truck', 'something broken', (640, 425), [(490, 250)], 'stack'),
            ('Resource', 'each room', 'CPU, memory, disk, network', (130, 425), [(110, 250)], 'stack'),
        ]),
    "jvm-perf": dict(
        out="jvm/img/perf", title="perf as a ceiling camera of the whole building without cooks' names",
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(100, 345), size=13,
        labels=[
            ('perf', 'ceiling camera', 'sees every process and the kernel', (400, 52), [(400, 132)], 'stack'),
            ('async-profiler', 'inspector in one kitchen', 'knows JVM method names', (140, 52), [(225, 200)], 'stack'),
            ('Kernel', 'hallway and dock', 'and every other process', (660, 52), [(660, 250)], 'stack'),
            ('Java frames', 'named cooks', 'save(), parse()', (110, 425), [(115, 250)], 'stack'),
            ('Missing symbols', 'cooks shown as ?', 'JIT code needs a perf map', (450, 425), [(470, 250)], 'stack'),
            ('Syscalls', 'hallway trips', 'calls into the kernel', (310, 425), [(325, 196)], 'stack'),
        ]),
    "jvm-ebpf": dict(
        out="jvm/img/ebpf", title='eBPF as an instruction left with the doorman',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(96, 345), size=13,
        labels=[
            ('Tracing by hand', 'reading every logbook', 'strace, log parsing: slow and huge', (110, 52), [(80, 180)], 'stack'),
            ('eBPF program', 'note at the door', 'a small program you load', (420, 52), [(472, 178)], 'stack'),
            ('BPF map', 'the tally', 'counts kept inside the kernel', (250, 425), [(226, 192)], 'stack'),
            ('In-kernel', 'the doorman counts', 'no copy of every event', (400, 425), [(360, 250)], 'stack'),
            ('Probe / hook', 'the door', 'syscall, function, network event', (530, 425), [(422, 300)], 'stack'),
            ('Output', 'one line every 10 s', 'bpftrace prints the summary', (690, 52), [(708, 192)], 'stack'),
        ]),
    "jvm-jit": dict(
        out="jvm/img/jit", title='JIT tiers: recipe binder, cheat card, head chef routine, cards wall',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(100, 345), size=13,
        labels=[
            ('Interpreter', 'reading the binder', 'line by line, slow', (100, 52), [(72, 222)], 'stack'),
            ('C1', 'quick cheat card', 'after a few hundred runs', (260, 52), [(293, 218)], 'stack'),
            ('C2', "head chef's routine", 'after thousands, fully optimised', (420, 52), [(457, 226)], 'stack'),
            ('Code cache', 'the wall of cards', 'where compiled code lives', (648, 52), [(648, 110)], 'stack'),
            ('Code cache full', 'no room for a new card', 'compilation stops, app slows', (650, 425), [(695, 306)], 'stack'),
        ]),
    "jvm-benchmarking": dict(
        out="jvm/img/benchmarking", title='Fair benchmark: warm up, consume the result, repeat in fresh JVMs',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(100, 345), size=13,
        labels=[
            ('Cold start', 'timing dish #1', 'measures reading, not cooking', (100, 52), [(90, 140)], 'stack'),
            ('Dead-code elimination', 'dish nobody eats', 'the JIT skips the work', (300, 52), [(312, 250)], 'stack'),
            ('Warmup iterations', 'practice first', 'let the JIT finish', (470, 52), [(502, 152)], 'stack'),
            ('Forks', 'fresh kitchen', 'a new JVM per run', (705, 52), [(705, 206)], 'stack'),
            ('Blackhole', 'every plate eaten', 'JMH consumes the result', (560, 425), [(590, 250)], 'stack'),
            ('JMH', 'the fair test', 'practice, eat every plate, repeat', (430, 425), [(470, 290)], 'stack'),
        ]),
    "jvm-load-testing": dict(
        out="jvm/img/load-testing", title='Closed model diner misses the crowd that open model counts',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(100, 345), size=13,
        labels=[
            ('Pause / stall', 'kitchen asleep 2 s', 'GC pause, lock, slow call', (100, 52), [(98, 140)], 'stack'),
            ('Closed model', 'one mystery diner', 'waits, then sends the next', (330, 52), [(420, 142)], 'stack'),
            ('Coordinated omission', 'only 1 slow plate', 'the test hides the wait', (300, 425), [(330, 236)], 'stack'),
            ('Open model', 'arrivals keep coming', 'fixed rate, no matter what', (620, 52), [(700, 150)], 'stack'),
            ('Queue', 'customers waiting', 'real users who felt the stall', (605, 425), [(605, 250)], 'stack'),
        ]),
    "jvm-code-costs": dict(
        out="jvm/img/code-costs", title='Small habits repeated thousands of times a second',
        fg="#2a1610", muted="#6b4f43", accent="#b52b0c", crop=(100, 345), size=13,
        labels=[
            ('Allocation per call', 'new knife per onion', 'new objects every time', (110, 52), [(44, 154)], 'stack'),
            ('Garbage', 'bin of used knives', 'work for the GC', (206, 425), [(206, 290)], 'stack'),
            ('N+1 calls', 'a call per tomato', 'one round trip per item', (380, 52), [(304, 154)], 'stack'),
            ('Batching', 'one order list', 'what you should do instead', (400, 425), [(432, 300)], 'stack'),
            ('Remote call', 'the supplier', 'database or HTTP', (560, 425), [(560, 220)], 'stack'),
            ('Hot path', '× 3000 / s', 'code that runs all the time', (700, 52), [(700, 130)], 'stack'),
        ]),
    "eks-overview": dict(
        out="eks/img/overview", title='An EKS cluster as a mall food court',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(84, 345), size=13,
        labels=[
            ('kubectl', 'your radio', 'talks to the mall office', (60, 52), [(58, 214)], 'stack'),
            ('Service / CoreDNS', 'directory board', 'find a station by name', (200, 52), [(182, 128)], 'stack'),
            ('AWS', 'the landlord', 'owns the building', (398, 52), [(640, 92)], 'stack'),
            ('Pod', 'cooking station', 'one cook at a counter', (560, 52), [(498, 200)], 'stack'),
            ('VPC IPs', 'parking spots', 'every pod needs one', (720, 52), [(746, 240)], 'stack'),
            ('Load balancer', 'entrance', 'traffic in from outside', (70, 425), [(124, 300)], 'stack'),
            ('IAM', 'keycard reader', 'who may do what', (185, 425), [(157, 282)], 'stack'),
            ('Node', 'kitchen stall', 'an EC2 instance', (322, 425), [(322, 300)], 'stack'),
            ('Scheduler', 'mall manager', 'picks a stall for each station', (500, 425), [(605, 280)], 'stack'),
            ('EBS', 'walk-in fridge', 'bolted to one floor (AZ)', (680, 425), [(664, 300)], 'stack'),
        ]),
    "eks-kubectl": dict(
        out="eks/img/kubectl", title='kubectl access: badge, radio channels, guest list',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(96, 345), size=13,
        labels=[
            ('AWS credentials', 'staff badge', 'who you are', (110, 52), [(110, 244)], 'stack'),
            ('kubeconfig', 'radio channels', 'every cluster you can reach', (260, 52), [(300, 150)], 'stack'),
            ('Cluster', 'mall office', 'the Kubernetes API', (615, 52), [(615, 110)], 'stack'),
            ('Current context', 'the channel tuned in', 'where commands go', (355, 425), [(410, 253)], 'stack'),
            ('Access entries', 'guest list', 'your name must be on it', (560, 425), [(600, 232)], 'stack'),
            ('RBAC', 'what you may touch', 'edit, view, or nothing', (720, 425), [(720, 300)], 'stack'),
        ]),
    "eks-pods": dict(
        out="eks/img/pods", title='Pod startup: scheduled, image pull, IP, config, running, back-off',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('Scheduled', 'stall assigned', 'the manager picks a node', (70, 52), [(60, 250)], 'stack'),
            ('Image pull', 'equipment delivery', 'from the registry (ECR)', (200, 52), [(180, 276)], 'stack'),
            ('Pod IP', 'parking spot', 'from the VPC subnet', (320, 425), [(268, 280)], 'stack'),
            ('ConfigMap / Secret', 'binder and safe', 'settings and passwords', (400, 52), [(400, 216)], 'stack'),
            ('Running', 'the cook starts', 'containers up', (560, 425), [(535, 262)], 'stack'),
            ('CrashLoopBackOff', 'longer waits each time', '10 s, 20 s, 40 s… up to 5 min', (690, 52), [(712, 150)], 'stack'),
        ]),
    "eks-scheduling": dict(
        out="eks/img/scheduling", title='The scheduler reads bookings (requests), not real usage',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('Node capacity', 'counter space', 'allocatable CPU and memory', (150, 52), [(150, 150)], 'stack'),
            ('Scheduler', 'mall manager', 'only reads the booking sheet', (560, 52), [(530, 150)], 'stack'),
            ('Pending pod', 'waiting station', 'no node has unbooked space', (712, 425), [(712, 262)], 'stack'),
            ('Requests', 'bookings', 'reserved, used or not', (120, 425), [(60, 300)], 'stack'),
            ('Real usage', 'counters actually used', 'half the stall is idle', (380, 425), [(360, 250)], 'stack'),
        ]),
    "eks-probes": dict(
        out="eks/img/probes", title='Readiness sign, liveness inspector, startup probe',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('Readiness ✓', 'OPEN sign', 'the Service sends traffic', (100, 52), [(138, 129)], 'stack'),
            ('Readiness ✗', 'sign off, cook keeps working', 'no traffic, no restart', (290, 52), [(322, 129)], 'stack'),
            ('Startup probe', "setting up, don't check", 'holds the other probes off', (470, 52), [(518, 129)], 'stack'),
            ('Liveness probe', 'inspector, 3 strikes', 'failureThreshold: 3', (640, 52), [(680, 138)], 'stack'),
            ('Restart', 'cook replaced', 'the kubelet kills the container', (700, 425), [(720, 290)], 'stack'),
            ('Endpoints', 'customers go next door', 'only ready pods get traffic', (200, 425), [(196, 300)], 'stack'),
        ]),
    "eks-resources": dict(
        out="eks/img/resources", title='Requests book counter space; limits are the counter edge',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(110, 345), size=13,
        labels=[
            ('Request', 'booked counter', 'what the scheduler reserves', (160, 52), [(72, 243)], 'stack'),
            ('Limit', 'counter edge', 'the most it may use', (300, 52), [(300, 196)], 'stack'),
            ('CPU throttled', 'made to wait', 'slower, not killed', (530, 52), [(590, 144)], 'stack'),
            ('Pod', 'a cooking station', 'sized by its requests', (110, 425), [(110, 300)], 'stack'),
            ('Unbooked space', 'room for new pods', 'allocatable minus requests', (380, 425), [(380, 290)], 'stack'),
            ('OOMKilled', 'removed by security', 'memory over the limit', (690, 425), [(690, 300)], 'stack'),
        ]),
    "eks-hpa": dict(
        out="eks/img/hpa", title='The HPA watches one gauge and opens or closes counters',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(104, 345), size=13,
        labels=[
            ('Metric', 'the gauge', 'CPU, memory or custom', (150, 52), [(120, 142)], 'stack'),
            ('Replicas', 'open counters', 'minReplicas to maxReplicas', (380, 52), [(410, 151)], 'stack'),
            ('Wrong metric', 'CPU looks fine', 'while the queue grows', (696, 52), [(696, 196)], 'stack'),
            ('HPA', 'floor supervisor', 'adds or removes pods', (70, 425), [(70, 290)], 'stack'),
            ('Target', 'the mark on the gauge', 'e.g. 60% CPU', (220, 425), [(174, 116)], 'stack'),
            ('Scale in', 'counter closed', 'a replica removed', (485, 425), [(485, 300)], 'stack'),
            ('Better metric', 'queue length', 'requests or queue depth', (650, 425), [(582, 300)], 'stack'),
        ]),
    "eks-nodes": dict(
        out="eks/img/nodes", title='Node groups, Cluster Autoscaler, Karpenter and Spot',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(104, 345), size=13,
        labels=[
            ('Managed node group', 'identical stalls', 'one instance type, leased ahead', (150, 52), [(150, 150)], 'stack'),
            ('Cluster Autoscaler', 'asks for one more', 'resizes the group', (340, 52), [(390, 134)], 'stack'),
            ('Spot', 'cheap, can be taken', 'two minutes of warning', (712, 52), [(758, 129)], 'stack'),
            ('Node', 'one stall', 'an EC2 instance', (70, 425), [(68, 300)], 'stack'),
            ('Karpenter', 'rents the right size', 'and hands back empty stalls', (430, 425), [(420, 300)], 'stack'),
            ('Instance type', 'stall size', 'picked to fit the waiting pods', (600, 425), [(565, 300)], 'stack'),
        ]),
    "eks-vpc-cni": dict(
        out="eks/img/vpc-cni", title='Every pod needs a parking spot (IP) from the subnet',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(96, 345), size=13,
        labels=[
            ('Pending pod', 'station with no spot', 'the node has CPU but no IP', (300, 52), [(364, 122)], 'stack'),
            ('Pod IP', 'a parking spot', 'one per pod', (470, 52), [(464, 192)], 'stack'),
            ('Subnet', 'the parking lot', 'a fixed range of IPs', (650, 52), [(720, 150)], 'stack'),
            ('Node', 'the stall', 'free counters, no free spots', (120, 425), [(120, 300)], 'stack'),
            ('ENI', 'a parking row', 'each holds a fixed number', (420, 425), [(430, 268)], 'stack'),
            ('Max pods', 'rows × spots', 'set by the instance type', (640, 425), [(640, 316)], 'stack'),
        ]),
    "eks-dns": dict(
        out="eks/img/dns", title='CoreDNS directory board, a Service counter, and ndots:5 lookups',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('CoreDNS', 'the directory board', 'answers name lookups', (105, 52), [(170, 150)], 'stack'),
            ('Service', 'counter 17', 'stable name and IP', (270, 52), [(285, 300)], 'stack'),
            ('ndots:5', 'search list first', 'four wasted lookups', (690, 52), [(600, 200)], 'stack'),
            ('Pods', 'stations that move', 'IPs change, the name stays', (400, 425), [(400, 300)], 'stack'),
            ('Lookup', 'a runner errand', 'every request pays it', (560, 425), [(560, 300)], 'stack'),
            ('Trailing dot', 'skip the list', 'stripe.com. is looked up as-is', (720, 425), [(720, 210)], 'stack'),
        ]),
    "eks-load-balancers": dict(
        out="eks/img/load-balancers", title='The load balancer host hears about closed counters late: a 502',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('Target group', "the host's list", 'pods the LB sends to', (140, 52), [(190, 141)], 'stack'),
            ('Deregistration', 'crossed off late', 'a few seconds of lag', (330, 52), [(325, 128)], 'stack'),
            ('502', 'angry customer', 'sent to an empty counter', (590, 52), [(570, 126)], 'stack'),
            ('preStop sleep', 'finish first', 'sleep before shutting down', (730, 52), [(717, 124)], 'stack'),
            ('Load balancer', 'mall entrance', 'ALB or NLB', (60, 425), [(50, 300)], 'stack'),
            ('Ready pod', 'open counter', 'in the target list', (290, 425), [(290, 300)], 'stack'),
            ('Terminating pod', 'packed up', 'already gone', (510, 425), [(510, 300)], 'stack'),
        ]),
    "eks-iam": dict(
        out="eks/img/iam", title='Pod keycards, the node master card, and AccessDenied',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('Pod Identity', 'its own keycard', 'one role per service account', (90, 52), [(101, 252)], 'stack'),
            ('AccessDenied', 'wrong card', 'the node role was used', (320, 52), [(390, 126)], 'stack'),
            ('IAM', 'the landlord', 'issues every card', (740, 52), [(765, 245)], 'stack'),
            ('Node role', 'the master card', 'what pods fall back to', (170, 425), [(177, 322)], 'stack'),
            ('IAM policy', 'what a card opens', 'one pantry, not all', (480, 425), [(480, 312)], 'stack'),
            ('AWS resource', 'a pantry', 'S3, DynamoDB, SQS', (640, 425), [(640, 312)], 'stack'),
        ]),
    "eks-storage": dict(
        out="eks/img/storage", title='An EBS volume is a fridge bolted to one floor (AZ)',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(88, 345), size=13,
        labels=[
            ('EBS volume', 'walk-in fridge', 'bolted to one AZ', (70, 52), [(70, 196)], 'stack'),
            ('Availability zone', 'one floor', 'a volume never leaves it', (440, 52), [(400, 200)], 'stack'),
            ('Pending pod', 'station waiting', 'its fridge is on floor 1', (232, 52), [(312, 262)], 'stack'),
            ('Scheduler', 'mall manager', "follows the volume's zone", (700, 52), [(770, 140)], 'stack'),
            ('Node', 'closed stall', 'drained or terminated', (215, 425), [(215, 300)], 'stack'),
            ('Free node', 'wrong floor', 'space, but in another AZ', (520, 425), [(520, 300)], 'stack'),
        ]),
    "eks-observability": dict(
        out="eks/img/observability", title='Events whiteboard, footfall metrics, and the audit camera left off',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('Events', 'the office whiteboard', 'what just happened', (140, 52), [(240, 150)], 'stack'),
            ('Metrics', 'footfall counter', 'numbers over time', (405, 52), [(450, 167)], 'stack'),
            ('Audit log', 'camera on every door', 'who did what to the API', (630, 52), [(632, 170)], 'stack'),
            ('Retention', 'wiped hourly', 'export to keep longer', (200, 425), [(224, 248)], 'stack'),
            ('Control plane logs', 'you switch them on', 'off by default on EKS', (700, 425), [(721, 281)], 'stack'),
        ]),
    "eks-upgrades": dict(
        out="eks/img/upgrades", title='Upgrade order: control plane, add-ons, then nodes one by one',
        fg="#1c1433", muted="#5a5275", accent="#5b21b6", crop=(100, 345), size=13,
        labels=[
            ('Control plane', 'the wiring', 'upgraded first', (85, 52), [(130, 200)], 'stack'),
            ('Add-ons', 'shared fittings', 'CoreDNS, VPC CNI, kube-proxy', (290, 52), [(300, 175)], 'stack'),
            ('Drain', 'move the station first', 'then close the old stall', (540, 52), [(545, 220)], 'stack'),
            ('Removed API', 'old plug type', 'fails on the next apply', (720, 52), [(722, 170)], 'stack'),
            ('Old node', 'closed after', 'cordoned and drained', (470, 425), [(480, 300)], 'stack'),
            ('Node upgrade', 'one stall at a time', 'new AMI, new node', (620, 425), [(620, 300)], 'stack'),
        ]),
}


def label_desktop(s, lab):
    term, eq, desc, (lx, ly), anchors, *rest = lab
    mode = rest[0] if rest else ""
    stack = mode == "stack"
    if mode == "nodesc":
        desc = None
    fg, muted, accent, size = s["fg"], s["muted"], s["accent"], s["size"]
    out = []
    if stack:
        out.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" font-weight="800">{escape(term)}</text>')
        out.append(f'<text x="{lx}" y="{ly + 18}" text-anchor="middle">= {escape(eq)}</text>')
        bottom = ly + 24
    else:
        out.append(f'<text x="{lx}" y="{ly}" text-anchor="middle"><tspan font-weight="800">{escape(term)}</tspan> = {escape(eq)}</text>')
        bottom = ly + 6
        if desc:
            out.append(f'<text x="{lx}" y="{ly + 18}" text-anchor="middle" font-size="{size - 2}" fill="{muted}">{escape(desc)}</text>')
            bottom = ly + 24
    for ax, ay in anchors:
        sy = bottom if ay > ly else ly - size - 2
        out.append(f'<line x1="{lx}" y1="{sy}" x2="{ax}" y2="{ay}" stroke="{accent}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    return "\n    ".join(out)


def build(name, s):
    drawing = (ROOT / "sketches" / f"{name}.svg").read_text()
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {{h}}" font-family="{FONT}" font-size="{s["size"]}" stroke-linecap="round" stroke-linejoin="round">\n  <title>{escape(s["title"])}</title>\n'

    labels = "\n    ".join(label_desktop(s, lab) for lab in s["labels"])
    desktop = head.format(h=460) + drawing + f'  <g fill="{s["fg"]}">\n    {labels}\n  </g>\n</svg>\n'
    (ROOT / f'{s["out"]}.svg').write_text(desktop)

    # Phone: crop the drawing, badge each part, list labels underneath at readable size.
    y0, y1 = s["crop"]
    ch = y1 - y0
    rows = len(s["labels"])
    h = ch + 30 + rows * 92
    badges, legend = [], []
    for i, (term, eq, desc, _, anchors, *_r) in enumerate(s["labels"], 1):
        ax, ay = anchors[0]
        badges.append(f'<g transform="translate({ax} {ay - y0})"><circle r="17" fill="{s["accent"]}" stroke="#fff" stroke-width="3"/><text y="7" text-anchor="middle" font-size="19" font-weight="800" fill="#fff">{i}</text></g>')
        ry = ch + 30 + (i - 1) * 92 + 34
        legend.append(f'<circle cx="40" cy="{ry - 10}" r="22" fill="{s["accent"]}"/><text x="40" y="{ry - 1}" text-anchor="middle" font-size="24" font-weight="800" fill="#fff">{i}</text>')
        legend.append(f'<text x="80" y="{ry}" font-size="31" fill="{s["fg"]}"><tspan font-weight="800">{escape(term)}</tspan> = {escape(eq)}</text>')
        if desc:
            legend.append(f'<text x="80" y="{ry + 34}" font-size="25" fill="{s["muted"]}">{escape(desc)}</text>')
    phone = (head.format(h=h)
             + f'  <svg y="0" width="800" height="{ch}" viewBox="0 {y0} 800 {ch}" overflow="hidden">\n{drawing}  </svg>\n'
             + "  " + "\n  ".join(badges) + "\n  " + "\n  ".join(legend) + "\n</svg>\n")
    (ROOT / f'{s["out"]}-m.svg').write_text(phone)


if __name__ == "__main__":
    for name, spec in SKETCHES.items():
        if (ROOT / "sketches" / f"{name}.svg").exists():
            build(name, spec)
            print("built", spec["out"])
