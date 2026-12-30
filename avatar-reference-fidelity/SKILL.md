# Build an Avatar From Reference Images Without Face Drift

## Build the reference set to a pass bar

- Define the pass bar before capturing anything, such as the subject alone or clearly dominant, adult, face clearly shown, and each frame distinct rather than a repeat of one screen. A frame that fails the bar does not count toward the target however many frames were pulled.

- Count only final passes toward the target the user set, and keep capturing until that many pass. Report the pass count and the pulled count separately, since mixing them makes a shortfall look like a finished set.

- Work efficiently toward the bar. Reuse time ranges and sources already known to yield passing frames, remove near duplicates mechanically first, and spend visual judgment only on the final selection instead of screening every frame by eye.

- Cull the set when the user refines the bar, such as keeping frames where the face is clearly shown even when the subject is not alone, and removing frames where the face is unclear. Report how many were removed and how many remain, and delete only the exact set the user named.

- Save the set where the user named, reusing the folder from earlier in the work when they point back to it rather than creating a new one. Verify the saved count and image quality in that folder before reporting, and bring representative frames to chat when the user asks to see them.

## Study the face before generating

- Study the reference images before any generation and write down the features that carry identity, such as face shape and length, feature positions and proportions, cheek fullness, jaw and overall contour, hair and distinguishing marks. Give that study to every maker you instruct, in the same words, so makers differ by tool and not by brief.

- Instruct each maker to learn from the full reference folder as far as its tool allows and to keep the original face as unchanged as possible. A generic attractive face in the same outfit or setting is a failure, however polished it looks.

- Watch for the known drift directions and name them in the brief, such as a face growing longer, fuller or thinner, features shifting toward a different ethnicity or age, and the overall feeling changing while individual features look plausible. Drift usually arrives as a small change in several of these at once.

## Compare makers and iterate on fidelity

- Run makers in parallel when the user wants candidates, label which maker produced each result, and show the results themselves in chat. Let the user mark failures and keepers, and add approved keepers to the base reference set for the next round instead of restarting from the full capture set.

- Treat a user verdict of different feeling, too long, too full or not the original as a fidelity failure to fix, not a taste note. Regenerate with the base images and closest keeper as references and the specific drift named as the correction, never by editing the live avatar image itself, and compare the new result beside the original reference before showing it.

- For video, start from the still images the user already approved rather than regenerating the face inside the video tool. State the duration, language, accent and line in the brief, and check the finished clip for face drift across its length, not only in its first frame.

- Direct the motion, not only the face. Keep head and neck movement minimal and let expression carry the animation, since a swaying or tilting head reads as unsettling even when the face is faithful. State the expression the user asked for as the main movement.

- Show a preview and keep the current avatar in place until the user approves the replacement. A rejected preview leaves the live avatar untouched while the next version is made, and replacing it first forces the user to live with a version they already declined.

- Verify each delivered file opens, matches the named duration or format, and sits in the folder the user named before reporting it done. A download that landed on another machine or surface is not delivered until it reaches the named place.

## Rotate and crop without compounding drift

- Start every rotation or revision from the base reference images, including any approved keepers added to that set, never by transforming the current avatar. Editing an already generated avatar compounds each round of drift, so the face walks away from the original even when each single edit looks small.

- Change only the attributes the user named for that rotation. When only expression and hairstyle are to change, wardrobe stays exactly as it is, and when wardrobe changes, face, expression and hairstyle stay. Restate the unchanged list in the brief each time rather than assuming the maker remembers it.

- Default to a front facing gaze with a neutral expression, a smile or a broad laugh unless the user asks for another mood. A sad or downcast face the user did not ask for is a failed candidate, however faithful the features are.

- Frame a headshot as a chest or shoulder shot, not waist up, and check body proportions before showing it. When the user asks for the shoulders to reach or be cropped by the left and right edges, that is a tighter framing of the same image, so crop and zoom the existing image mechanically instead of regenerating it. Regenerating for a zoom changes the face and body the user only asked to enlarge.

- Verify the requested change actually happened before showing the preview, by comparing it beside the reference and the previous version. Face width at the forehead and cheekbones, shoulder position at the frame edges and expression are measurable in the image itself. When the change is not visibly there, say so and redo it instead of presenting it as done and making the user catch it.

- When generated variants keep drifting after repeated corrections, or the user settles on the originals, rotate the original base images as they are with no generation at all. An unchanged original beats a fresh variant with a different face, and the rotation report names which base image is now live.

- Keep the base set exact as the user curates it. Add the images they add, exclude any attachment they exclude such as a video among stills, and report the resulting count, since a wrong base set silently changes every later rotation.


## Alternatives for better results

- Pick a small representative subset of the clearest, most varied passing frames for makers that accept few references, and keep the full set for makers that can study a folder. Ten strong references usually carry identity better than a hundred mixed ones.

- Score each candidate against the written feature list before showing it, and drop candidates that already drift on face length or contour. The user should judge close candidates, not rediscover obvious drift.
