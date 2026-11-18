# Changelog

All notable changes to this project will be documented in this file.

## [5.1.0] - 2026-11-18

This is the last release of WarpPipe. It continues as part of Warp Studio.

### Added

- **A notice on every page load**: a toast says that WarpPipe has moved to Warp Studio and will get no more updates

### Changed

- **WarpPipe switches itself off when Warp Studio is installed and will run**: no nodes, no web files and no routes load, and one line in the log says so. You can then uninstall WarpPipe; its data lives in ComfyUI's user folder and stays. While an older Civitai Updater (before 1.10.0) still keeps Warp Studio switched off, WarpPipe stays on, so your nodes never go missing

## [5.0.0] - 2026-11-12

This release also brings everything listed under 4.2.0, which was not released on its own.

### Added

- **LoRA suggestions in the Prompt Writer**: optional list of the LoRAs for the chosen model; trigger words of active LoRAs are used and others suggested, added only with **+**. Each version shows the LoRAs that were on with a check, and while LoRAs are active the LLM keeps close to them and suggests at most two
- **Sections in the Prompt + LoRAs boxes**: a `////` line starts a section that folds while you type, from a slim margin with ▾ and ▸ and a count of its lines (`//// Style ··· 6 lines`). Folding never changes the text: folded text is still saved and sent, and folded LoRAs still load. What is folded is saved with the node
- **The prompt boxes are a code editor**: CodeMirror 6, with everything the boxes did before - colours, `/` completion, trigger words, weights, moving lines, `Ctrl+/`, the strip, the band, the **✨ AI** button. `Ctrl+Z` and `Ctrl+Y` are its own history, and each action is one step. ComfyUI still saves and queues from its own text box, which stays in place, hidden, so nothing about a workflow changes
- **Setting `WarpPipe.CodeEditor`** (on by default, under WarpPipe in the settings): off gives plain text boxes without folding. A browser that cannot load the editor gets the same, with a warning in the console
- **Ctrl+/ on a selection** comments or uncomments every selected line
- **Save Image (Civitai) compares**: it shows what it saved in the same slider as Warp Compare, against the images of the node marked **Use as before image** in the same run; without a mark it shows the saved images whole. The saved images still reach the queue as before
- **What the next request does** in the Prompt Writer: **Edit v3 · newest** (or an older version), **Edit current prompt** (the text of the **For** node, read when you send) or **New prompt**. Each write is one card with what it changed, the request and the prompt
- **The Prompt Writer's input is one box**: images above the text, and under it the image button, what the next request does, the LoRA choice and a round send button of fixed size that turns into a stop button. The header, the chats and the cards use ComfyUI's own icons. The model, system prompt, temperature, title model, server and key sit under the cog in the rail; the chat's title and **For** head the chat, whose versions sit in a reading column
- **Live writing**: the card of a write in progress shows waiting, thinking or writing, the seconds and an estimate of the tokens so far, the model's thinking as it comes (for models that send it) and the prompt as it is written. A finished version keeps the thinking, folded. **Stop** ends the request at the provider
- **What changed**: each version says what changed from the one it edits, in words added and removed; **Show changes** shows a small edit in the new text, with each replaced piece small above what replaced it, and puts a rewrite side by side with the version before
- **Thinking level** in the Prompt Writer settings: Model default, Off, Minimal, Low, Medium, High, Extra high or Max, sent as `reasoning_effort` (setting `WarpPipe.PromptWriter.ReasoningEffort`)
- **Request log**: every request is logged to `ComfyUI/user/warppipe_llm_log.jsonl` as one line when it is sent and one with its outcome (text with thinking and suggestions, question, error or stopped, plus usage, cost and seconds). Never the key or image data; moves to `.1` at about 20 MB
- **A failed request survives a reload**: the red card is kept with its chat, and **Retry** uses the current model, system prompt, temperature and server
- **Write a request again**: the arrow on a version's request puts it back into the input with its images and what it edited, and deletes nothing
- **Questions**: when the LLM asks instead of writing (it is told to start with `===QUESTION===`), the reply is a question card, the send button answers, and the answer goes with the request and what it edits
- **Top bar buttons**: **Active group** jumps to the active Warp Send, **Workflow** jumps to Warp Select
- **Prompt Writer**: a chat-style pop-up, opened from the **✨ AI** button on every Prompt + LoRAs, where an LLM writes an image prompt from your request, images and own system prompt file. Each answer is a version you can edit, continue from, or send to any Prompt + LoRAs with **Send to prompt** as one undo step. Status shows the cost, duration and tokens (`0.3 ¢ · 8 s · 1,812 → 640 tokens`). Several chats write at once and keep going after the pop-up closes, with a yellow button, a green dot and a toast to say where they are; **Stop** cancels. Chats are stored in the ComfyUI user folder, never in a workflow or images. NanoGPT is the default, with its model list, prices and vision marks; any OpenAI-compatible server (LM Studio, Ollama, llama.cpp) works through the base URL
- **Keys stay on the server**: typed once under ⚙ (saved to `user/warppipe_llm_keys.json` for that host, kept across restarts, never readable from the browser), or `NANOGPT_API_KEY`. A key is sent only to its own host, also when a server redirects, and no key is ever stored in a workflow, an image or the browser
- **Settings `WarpPipe.PromptWriter.*`**: `BaseUrl`, `Model`, `SystemPrompt` and `Temperature` hold the pop-up's choices; `SystemPromptDir` is the folder of system prompts, and only `.txt` files directly in it are listed
- **Routes**: `GET /warppipe/llm/models`, `GET /warppipe/llm/system_prompts`, `GET /warppipe/llm/system_prompt`, `GET /warppipe/llm/key_status`, `POST /warppipe/llm/key`, `POST /warppipe/llm/title`, `POST /warppipe/llm/write` (streams its answer as NDJSON)

### Changed

- **A smaller download from the Comfy Registry**: the package leaves out what only building and testing the pack needs (tests, frontend tooling and its `package-lock.json`, design notes) and the full-size originals of the icon and banner, so it is about 3.3 MB instead of 13.8 MB. Nothing that runs in ComfyUI is left out; `.comfyignore` lists what stays out

## [4.2.0] - not released on its own, part of 5.0.0

### Added

- **Warp Send and Warp Select**: choose which model group runs without moving a wire. A Warp Send sits in each group and passes the Warp through with an index and a name; the one you activate (big **activate** button, which reads **active** on the active Send) is the one that runs. The active Send is fully green, inactive Sends are fully red with a line "active: <name>". A Warp Select in the hub lists the Sends by index and outputs the warp and its index, is green while the route is valid and red otherwise, and has a button that jumps to the active group. The queue is blocked with a clear message when no Send is active, the active one is muted or bypassed (itself or a subgraph it sits in), two Sends share a name or an index, or the active one has no warp input. Warp Select exists only in the frontend, so it adds no node to the backend graph
- **Results in the active Send without links**: the final is the images Save Image (Civitai) shows in that run; the before is the images of the node marked with right-click "Use as before image" (one per workflow, shown with a "before" badge; "Remove before-image mark" clears it). They go to the Send that was active when the run was queued, stay until the page is reloaded and are not saved with the workflow
- **Warp Compare**: a new node that compares `before` (left, labelled "before") and `after` (right, labelled "after") with a slider that follows the mouse and ◀ i/n ▶ arrows to step through pairs (before 1/after 1, before 2/after 2); a pair with only one side shows that image whole. The later image is always on the right; Warp Send's compare view labels its sides "first" (left) and "final" (right). It replaces rgthree's Image Comparer in WarpPipe workflows
- **Nodes 2.0 support**: the compare view is a DOM widget, so Warp Send and Warp Compare work in both the classic canvas and Vue nodes
- **Live preview in Warp Send**: the sampling preview and the compare view with batch arrows are shown on the Send of the active group. Previews need ComfyUI started with `--preview-method auto`
- **The prompt has a band of its own**: drag the bottom edge of the prompt, under the strip, and it grows or shrinks by exactly that, the way a list does - the boxes below move with the edge and the node takes up the difference, so the prompt and each list are sized independently. The prompt had no handle at all: it took whatever the node had left, so making it taller meant resizing the whole node from its corner, and making a list taller and the prompt shorter took two different gestures. A drag is one step of undo and survives a save, a reload and a browser refresh; nothing is added to `widgets_values`, and a loaded workflow keeps the size it was saved at. Double-clicking the band makes the prompt just tall enough for its text, up to forty lines

### Changed

- **Size presets you can read**: `3:4 · 1152×1536 · 1.8 MP` instead of `Portrait (high-res)         |  3:4   |  1152 ×  1536  |  1.77 MP`. The old labels padded each column with runs of spaces to line up in a monospace font the widget does not use, so a 280px combo showed a use case and the start of the blanks. The size and the megapixels are what tell the presets apart, so they are all a label says now; the tooltip says which model families like which pixel count. On the node the widget is called **size**, so the name and the preset both fit in 280px; `size_preset` is still the input's name in saved workflows and the API
- **Every preset is a multiple of 16**: FLUX.2, MOSS-Image and Qwen-Image 2.1 work on a sixteenth-size latent, and Qwen-Image, Z-Image, Krea 2 and Anima on 2×2 patches, so 1224, 1640, 1368 and 1080 were rounded or padded by the model. They are 1232, 1632, 1360 and 1088 now. A 3:4 and a 4:3 at 1 MP (864×1152, 1152×864) join the list, for SDXL, Anima and Krea 2 Raw
- **Old presets still load**: a workflow saved with the old labels runs at the same size - those four aside - over the API as well as in the editor, where the Provider shows the new label as soon as it opens

### Fixed

- **The Provider's latent fits any model**: it now says it was made at an eighth of the size, as ComfyUI's own Empty Latent Image does, and KSampler and SamplerCustomAdvanced resize it for a model on a sixteenth-size grid. Unlabelled, FLUX.2 and MOSS-Image took it for their own grid and rendered at twice the width and twice the height asked for, which is why a MOSS-Image group needed an Empty Flux 2 Latent beside the Provider
- **LoRAs filed beside a checkpoint without a sidecar are not orange**: a checkpoint with no `.civitai.info` - Kromoss, say, which comes from Hugging Face and will never have one - is known by its folder, and `moss` was held against sidecar bases like `MOSS Image`. Every properly tagged LoRA for it read as made for another model, `/` hid them and the browser dimmed their family: 30 of the 32 in one real `Lora\moss\`. A LoRA filed in the folder of the same name now counts as made for it; anything else is compared as before, and the warning says the model is *filed under* `moss` rather than calling that its base
- **A list that is switched off no longer takes the clicks below it**: with the second LoRA list off, its box was hidden but the frame ComfyUI places around every text box stayed on the page. Given no height, that frame filled the whole canvas from where the list would have been, invisible and on top, so clicks meant for the nodes underneath - the Models node of the next group down, say - went to it instead. The box now tells the frontend it is hidden, and the frame goes with it

## [4.1.1] - 2026-10-27

### Fixed

- **A Turbo model takes its base's LoRAs**: Civitai files a Turbo finetune under a base of its own, so on a Krea 2 Turbo checkpoint every Krea 2 LoRA read orange, `/` suggested none of them and the browser dimmed the whole family - 191 LoRAs in one real collection, all of which load and apply. A Turbo is the same model distilled to fewer steps, so it now counts as its base: `Krea 2 Turbo` is `Krea 2`, and `ZImageTurbo` and `ZImageBase` meet at `ZImage`

## [4.1.0] - 2026-10-18

### Added

- **The LoRAs have a box of their own**: the prompt is prose again, and the tags live in a short list under it - two lines tall, growing with what it holds, up to six. Everything the prompt box does the list does too: colouring, `/` completion, `Ctrl+↑`/`Ctrl+↓` weights, `Ctrl+/` off, `Alt+↑`/`Alt+↓` order. Tags written into the prompt still load, because that is how an A1111 prompt arrives, and the strip offers to move them down into the list
- **A list can be given a height by hand**: drag the band along its bottom edge - a short bar in the middle marks it - and the node grows by what you take, rather than the prompt above it being squeezed. The height is kept in the node's properties, so it survives a save, and it is one step of undo; double-clicking the band hands it back and the box fits the list again
- **A second LoRA list, for a second pass**: switching **Model 2** to *its own LoRAs* opens a list that feeds the new `model_2` output, for a sampler that runs two models over one picture - base then turbo, high noise then low. Each pass takes its own files at its own weights, which is what those setups actually need: the same LoRA at 1.00 on the base and 0.40 on the turbo, or a high-noise file on one pass and its low-noise twin on the other. One prompt above both says what the picture is
- **`model_2` input and output**: the second model the second list is applied to, named to match the `model_1` and `model_2` a Warp already carries. It is the last output, because outputs are restored by position and anything in front of the existing three would move every link in a workflow saved before it
- **A trigger word says whose it is**: hover a green word for the LoRA that declares it, and which model it is on when there are two lists. With the caret in one, the strip shows that LoRA the way it shows a tag, led by the word - `neon rain from Neon Rain` - with `off` when it is not loaded and `+1` when another LoRA declares the same word. Words had all been one green, so in a prompt with five LoRAs there was no telling which word was whose without opening each one
- **One LoRA, picked out everywhere**: with the caret in a tag or in one of its words, that LoRA's tag and every one of its words get a soft background in all the boxes - the word in the prose and its tag two boxes down light up together

### Changed

- **Trigger words go in the prompt**: `Tab` on a tag, and the strip's word buttons, write the words into the prompt at the end of the line the caret was last on - they are prose, and the prompt is where prose goes. The grey offer is drawn there too, so it is shown where it will land, and typing carries on in the box that asked. A tag written inline in the prompt still takes its words on its own line, after it
- **Browse LoRAs writes into the list** rather than wherever the caret last was, unless the caret is in one of the boxes at the time
- **Trigger words of a LoRA that is not loaded are a dimmer green**: switched off with `//`, at weight 0, or in the second list while it is off. They were coloured exactly like the words of a LoRA in use, which said the opposite of what would happen. They are still coloured, because they are still that LoRA's words and the prompt still sends them; a word two LoRAs declare stays bright while either is loaded
- **The strip's offer takes a click anywhere on its line**, not only on the chip at the end of it. The chip is 15px tall before the canvas scales it, so on a node zoomed out to fit it was a few pixels of target, and the words beside it read as part of the same control. It also says how many tags it moved, because on a tall node the whole change can happen off the part of it you are looking at

### Fixed

- **The prompt no longer jumps a line at the bottom**: with the box scrolled to the end, the coloured text could shift a line and back every half second, in time with the caret. The layer behind the textarea was being laid out halfway through re-measuring, without the scrollbar's width, and its scroll was clamped short until the next sync
- **A trigger word is only coloured as a whole word**: a LoRA declaring `red` coloured the middle of *cluttered*, and one declaring `art` the middle of *party*. Words are matched up to the edge of a word in any script, so `(masterpiece)` and `über` still match as written. The details window dims a word as already written by the same rule, where `red` used to count as written because the prompt said *cluttered*
- **Hovering a red or orange tag gives the reason, as the docs said it did**: the reason was written onto the coloured layer, which sits under the textarea and takes no pointer events, so it was never shown. The textarea now takes the title of whatever coloured text is under the pointer. Under Nodes 2.0 the box's own tooltip stands aside while it does, rather than the two stacking
- **The strip opens a LoRA's details again**: clicking the name or the thumbnail did nothing. ComfyUI blurs every text widget on any mousedown outside it, the strip clears when the box loses its caret, and so the name was gone before the button came back up. A press on the strip now leaves the caret where it was

## [4.0.2] - 2026-09-09

### Fixed

- **Refreshing node definitions now refreshes the LoRA library too**: pressing `r`, or using the menu, reloaded every other node's model lists but not ours. The library is cached in the browser, so a LoRA added since the tab was opened stayed unknown - its tag read red and completion never offered it. The prompt box and the browser share one cache and both pick it up now, along with any `.civitai.info` written since

## [4.0.1] - 2026-09-01

### Fixed

- **Even card heights in the LoRA browser**: a card's height came from its content, so a missing creator, a name that wrapped to two lines, or trigger words each added or removed a row and the grid went ragged. Every row now states its height in pixels and the trigger count moved onto the preview as a badge, which costs no height at all
- **The no-preview placeholder ran 24px tall**: it carried padding without `border-box`, so a card with no preview image pushed its own caption down and clipped the base-model line off the bottom

### Added

- **Open a model's page from the browser**: each card carries a ↗ to its Civitai page, as a control of its own rather than a modifier on the click that inserts the tag. Cards whose sidecar records no source do not show one

## [4.0.0] - 2026-09-01

### Added

- **Save Image (Civitai)** node: writes an A1111-style `parameters` block that Civitai parses, so uploaded images show their prompt, sampler settings and linked resources. Embedding the ComfyUI workflow stays optional via a toggle.
- **Resource identification**: checkpoints and LoRAs are identified by AutoV2 hash (the first 10 characters of the file's SHA256). Hashes are read from `.civitai.info` sidecars when present and otherwise computed once and cached on disk.
- **Prompt + LoRAs** node: write the prompt and its LoRAs in one text box using A1111 `<lora:name:weight>` syntax. A tag may name any unambiguous fragment of a filename, so long foldered names do not have to be typed in full. Nothing is added to the prompt: trigger words go in by hand, where they can be read and edited like the rest of it.
- **Prompt notes**: anything after `//` is removed before the prompt is encoded, so a line can be commented out - including a LoRA tag, which then does not load. The prompt is tidied afterwards so a removed tag leaves no stranded spaces or doubled commas.
- **A coloured prompt box**: tags, notes and trigger words are coloured as you type, with a red tag for a name that matches no file and an orange one for a file made for another base model. One line under the prompt describes whichever tag the caret is in - its preview, creator, weight and trigger words - and opens the full details.
- **Editing verbs on the text**: `Ctrl+↑`/`Ctrl+↓` change a tag's weight, `Ctrl+/` comments a line out (which switches that LoRA off), and `Alt+↑`/`Alt+↓` reorder. Each is an ordinary edit that the browser's own undo understands.
- **`/` in the prompt** completes inline over both LoRAs and embeddings, drawn as grey text rather than a popover, inserting `<lora:...>` or `embedding:...` as appropriate. `Tab` on an existing tag offers that LoRA's trigger words.
- **Embeddings index**: a `/warppipe/embeddings` route, in the same shape as the LoRA index.
- **Friendlier node labels**: widgets read Prompt, Trigger words and Apply to, with tooltips.
- **LoRA browser**: a Browse button on the Prompt + LoRAs node opens a library modal - a rail of model families with counts, a searchable grid of preview cards, and click-to-insert. The family of the model wired into the node is pinned and the rest dimmed, so 761 LoRAs narrow to the ones that can actually apply. Cards insert the bare filename, which resolves uniquely for all 761.
- **LoRA library index**: a `/warppipe/loras` route listing every LoRA with its creator, name, version, folder, base model and trigger words, parsed from the `creator - name - version (base)` filename convention and the `.civitai.info` sidecar. Built for 761 files in 0.65s, 227 KB of JSON.
- **Thumbnail cache**: a `/warppipe/lora/thumbnail` route serving 320px WebP previews, cached by path and mtime. Preview images average 1.27 MB each and total about a gigabyte; the cached thumbnails are 6-9 KB, built in 28ms and served in under a millisecond after that.
- **Dated filenames**: `filename_prefix` accepts `%date:FORMAT%`, e.g. `%date:yy-MM-dd hh-mm-ss%`. ComfyUI expands this in its frontend only, so prompts sent over the API never saw it; expanding it server-side makes both paths behave alike.
- **LoRA tag matching**: tags are matched against the full name, the bare filename, every word in any order, or a unique fragment, ignoring case and slash direction. A tag matching nothing or several files stops the run naming what it matched, rather than quietly producing an image without the LoRA.
- **Model detection**: recognises loaders by the input they carry (`ckpt_name`, `unet_name`), so checkpoint, UNet/diffusion and GGUF loaders are all found without naming each pack. The model field on the node is an override, not a requirement.
- **Upstream tracing**: resources are collected only from nodes that actually fed the saved image, so unrelated branches of a large workflow do not contribute the wrong model or LoRA.
- **LoRA detection**: reads ComfyUI's own loaders, the stacked slot format used by rgthree's Power Lora Loader (skipping disabled slots), and `<lora:name:weight>` tags written into the prompt.

### Fixed

- **Every node registered on both paths**: `WARPPIPE_ENABLE_V3=1` registered five of the seven nodes, so a workflow using Save Image (Civitai) or Prompt + LoRAs failed to open with nothing said about why. Both paths are now built from one table, and a node missing a V3 schema is reported at startup
- **Nearest model on a tie**: with several checkpoints at the same distance from the saved image, the metadata credited whichever filename sorted first rather than the one the graph listed first
- **Scheduler coercion**: `SAFE_SAMPLERS` and `SAFE_SCHEDULERS` referenced ComfyUI's own lists rather than copying them, so anything another pack appended later walked through `coerce_scheduler` untouched - the one thing it exists to prevent
- **Interrupted cache writes**: the hash cache and the thumbnail cache wrote straight to their final paths, leaving a truncated file behind if anything interrupted them. Both now write through a temporary file and rename
- **Frontend teardown**: the Prompt + LoRAs node left a 100ms timer, a MutationObserver and its strip behind when the node was removed, so they ran for the rest of the session against a page that was gone
- **Escaped library markup**: model names, versions and base models came from filenames and downloaded sidecars but were written into the browser's rows as markup
- **The frontend was missing from built wheels**: `package-data` listed `web/docs/*.md` but no JavaScript, so an install from the registry had a `web/` directory containing only documentation - no prompt UI, no library browser, no save-node labels
- **Dead code in the save node**: a branch preferring "LoRAs recorded in the warp" could never run, because nothing ever wrote them there. The graph scan already reads the Prompt + LoRAs node's tags

### Documentation

- **Rewritten README**, compact and built to be scanned: what the pack does, three screenshots, install, the node table, and links out. Everything longer moved to the wiki
- **Screenshots taken from a real ComfyUI** rather than described in prose, captured against a generated demo LoRA folder so no personal library appears
- **[WIKI.md](WIKI.md)**: getting started, usage, a node reference, the HTTP API, architecture, development and troubleshooting, in one file. The README is the shop window; the detail lives there
- **The Civitai Updater relationship, written down**: which sidecar field feeds which feature, and exactly what stops working without one. Only the AutoV2 hash has a fallback
- **A new example workflow**: two model configurations, Krea 2 and Z-Image Turbo, each with its own Warp, switched into one shared pipeline. The generated image carries both the workflow and the Civitai `parameters` block it was saved with
- **Assets restructured** into `assets/registry/` (sized and quantised for the listing - the banner went from 4.8 MB to 487 KB), `assets/docs/` (screenshots, 352 KB for six) and `assets/source/` (the originals)
- **Corrected the node help**: the Prompt + LoRAs page described a "Trigger words" setting that does not exist and then contradicted itself 25 lines later; the save page described a recorded-LoRA path that was never built

### Improved

- **Frontend lint and formatting**: eslint and prettier over `web/`, checked in CI in a job of their own. A third of this pack by volume had no automated checks at all
- **One library cache**: the prompt and the browser each held their own and fetched the index separately; they now share one, so the server indexes the model folder once
- **Single sidecar read per model**: indexing a library opened and parsed every `.civitai.info` twice, once for the payload and once more for its trigger words
- **Reproducible CI toolchain**: Pinned `build`, `pytest`, and `ruff` so lint and test results depend on the repository rather than on when a build happens to run
- **Explicit lint rule set**: Selected ruff rules in `pyproject.toml`, documenting the rule families that ComfyUI's conventions make unactionable (framework-mandated method names, the node-pack directory name, and emoji in display names)
- **Modernized annotations**: Internal type hints now use PEP 585 builtins, and the fallback sampler shims are annotated with `ClassVar`
- **Version-gated publishing**: The registry workflow now publishes only when the version in `pyproject.toml` actually changes, so metadata edits no longer force a version bump

## [3.3.0] - 2026-08-30

### Added

- Unit tests for legacy and V3 registration, bundle round-trips, storage cleanup, scheduler compatibility, and latent validation
- GitHub Actions validation on Python 3.9 and 3.13, including lint, formatting, tests, and package builds

### Fixed

- Removed the process-wide ComfyUI input-validator monkey-patch and switched V3 enum outputs to the native `io.Combo.Output` schema
- Preserved backend type checks for non-enum Warp links while allowing sampler and scheduler enums from compatible node packs
- Corrected V3 registration so `comfy_entrypoint` and legacy node mappings are never exported simultaneously
- Enforced the warp-storage hard cap on insertion and made stale/orphan cleanup atomic
- Preserved `None` for fields absent from a warp instead of inventing sampler, scheduler, and dimension defaults
- Rejected invalid linked dimensions and batch sizes before creating inconsistent latent tensors
- Corrected package configuration so built wheels contain the WarpPipe Python package and node documentation

## [3.2.1] - 2026-06-14

### Fixed

- **Combo enum validation compatibility**: Added a narrow compatibility patch for ComfyUI builds that expose sampler and scheduler combo outputs as comma-joined enum strings, preventing false `Return type mismatch` errors when linking WarpPipe sampler/scheduler values into `COMBO` or list-backed sampler inputs.
- **Linked sampler/scheduler inputs**: Updated Warp and FD Scheduler Adapter validation signatures so linked enum inputs from other node packs can be accepted and normalized by WarpPipe.
- **V3 registration stability**: Made V3 schema node registration opt-in with `WARPPIPE_ENABLE_V3=1` while keeping legacy node mappings as the default path for saved workflow compatibility.

## [3.2.0] - 2026-06-10

### Added

- **ComfyUI V3 schema support**: Added optional `comfy_entrypoint()` registration with schema-backed V3 node classes when `comfy_api` is available, while keeping legacy mappings for older ComfyUI installs

### Improved

- **Local import validation**: Expanded the development fallback sampler mock so `warp_pipe.py` can be imported outside a ComfyUI checkout for smoke testing
- **Developer skills**: Updated local ComfyUI development, testing, and publishing skills with V3 migration guidance

## [3.1.0] - 2026-02-15

### Added

- **RES4LYF compatibility**: Globally registers `beta57` and `bong_tangent` schedulers in `comfy.samplers.SCHEDULER_NAMES` and `SCHEDULER_HANDLERS` so other nodes (like FaceDetailer) pick them up even if RES4LYF hasn't loaded yet

### Improved

- **Dynamic FD_SCHEDULERS**: Replaced hardcoded scheduler list with `list(comfy.samplers.SCHEDULER_HANDLERS) + IMPACT_PACK_SCHEDULERS` to stay in sync with ComfyUI's built-in schedulers
- **Consistent display names**: Unified all node display names to use the spiral emoji

## [3.0.0] - 2026-02-09

### Breaking Changes

- **Renamed custom data type** from `CONTROL` to `WARPPIPE` for uniqueness and to avoid collisions with other node packs. Existing workflows may need Warp-to-Unwarp connections manually reconnected once.
- **Renamed registry package** from `comfyui-warppipe` to `warppipe` per ComfyUI best practice. Install with `comfy node install warppipe`.

### Added

- **Node documentation**: Rich markdown help pages for all 5 nodes, displayed in ComfyUI's node docs panel
- **VALIDATE_INPUTS** on Dead End node for proper wildcard (`*`) input type support per ComfyUI docs
- **OS-independent classifier** in pyproject.toml for registry compatibility
- **`web/` directory** created to match the `WEB_DIRECTORY` export

### Fixed

- **Memory leak**: Warp storage now has automatic time-based cleanup (entries expire after 1 hour) and a 256-entry hard cap to prevent unbounded memory growth
- **Noisy console output**: Replaced all debug `print()` statements with Python `logging` module (`WarpPipe` logger). Use DEBUG level to see internal details.

## [2.2.0] - 2025-12-31

### Added

- Expanded resolution presets in Warp Provider node:
  - Added support for various aspect ratios: 9:16, 3:4, 2:3, 4:5, 1:1, 5:4, 3:2, 4:3, 16:9
  - Included specific resolutions optimized for SDXL
  - Added detailed labels showing aspect ratio, resolution, and megapixel count
  - Sorted presets by aspect ratio and size for better usability

## [2.1.0] - 2025-12-15

### Added

- **Dead End** node for workflow debugging and branch control
- Accepts any input type using universal `*` type specifier
- True dead end: produces no outputs and doesn't trigger execution

### Fixed

- Made Unwarp node input optional to prevent errors when no warp is connected
- Graceful error handling: returns None values instead of throwing errors

## [2.0.0] - 2025-12-01

### Added

- **Warp Provider** node with preset dimensions and latent generation
- **FD Scheduler Adapter** for FaceDetailer compatibility
- Enhanced scheduler compatibility with automatic coercion system
- Support for mask data type
- Multiple sampling steps (steps_1, steps_2, steps_3)
- Thread-safe storage implementation with proper locking

### Improved

- Error handling and validation with ComfyUI import fallbacks
- Code structure with detailed docstrings

## [1.0.0] - 2025-11-01

### Added

- Initial release
- **Warp** and **Unwarp** nodes for data bundling
- Support for all major ComfyUI data types (MODEL, CLIP, VAE, CONDITIONING, IMAGE, LATENT, etc.)
