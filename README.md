<div align="center">

# Awesome Craft ImageGen [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.

<img src="assets/craft-imagegen.svg" alt="Pixel-art workshop with a canvas on a stand, a node-graph desk and an upscale board on a workbench, labelled CRAFT IMAGEGEN" width="100%">

![Tools](https://img.shields.io/badge/tools-51-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-980.9k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-ImageGen?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-ImageGen?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen/commits/main)

</div>

Open-source tools can now cover a large part of a local image-generation workflow: open model repositories, desktop and web UIs, training and LoRA tools, ControlNet-style guidance and editing, upscaling and restoration, ComfyUI node packs, and serving or acceleration libraries. The Hugging Face Diffusers library is listed in Awesome Craft AI, not here. Video generation models and workflows are listed in Awesome Craft VideoGen. Video editors, FFmpeg, Remotion, subtitles and screen recording are listed in Awesome Craft Video. Traditional photo editors are listed in Awesome Craft Creative. Some of the UIs below also appear in Awesome Craft Agents. This list does not include NSFW-focused tools, or deepfake and face-swap tools built for impersonation. InstantID is a widely used identity-preserving adapter and is listed with a consent requirement. Every GitHub entry below was checked on 2026-11-17. Check each project's code licence and, separately, the licence of any model weights you download. Some model weights use a non-commercial licence, a custom community licence or OpenRAIL; those cases are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [Open models](#open-models)
- [UIs and frontends](#uis-and-frontends)
- [Libraries](#libraries)
- [Fine-tuning and LoRA](#fine-tuning-and-lora)
- [Control and editing](#control-and-editing)
- [Upscaling and restoration](#upscaling-and-restoration)
- [ComfyUI node packs](#comfyui-node-packs)
- [Serving and acceleration](#serving-and-acceleration)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">51</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">980.9k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">124.2k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">17/51</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-17. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-17. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-17. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">980.9k</span>) and combined forks (<span class="ev-est">124.2k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (51 of 51 entries for stars, 51 of 51 for forks).
- Pushed in the last 30 days (<span class="ev-est">17/51</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-18. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Stable Diffusion WebUI</b></td><td>UIs and frontends</td><td align="right"><span class="ev-fact">165.3k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>ComfyUI</b></td><td>UIs and frontends</td><td align="right"><span class="ev-fact">147.3k</span></td><td><code>██████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Stable Diffusion</b></td><td>Open models</td><td align="right"><span class="ev-fact">73.6k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">4</td><td><b>Fooocus</b></td><td>UIs and frontends</td><td align="right"><span class="ev-fact">53.9k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">5</td><td><b>Upscayl</b></td><td>Upscaling and restoration</td><td align="right"><span class="ev-fact">52.8k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">6</td><td><b>GFPGAN</b></td><td>Upscaling and restoration</td><td align="right"><span class="ev-fact">37.7k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">7</td><td><b>Real-ESRGAN</b></td><td>Upscaling and restoration</td><td align="right"><span class="ev-fact">37.5k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">8</td><td><b>ControlNet</b></td><td>Control and editing</td><td align="right"><span class="ev-fact">34.2k</span></td><td><code>████</code></td></tr>
<tr><td align="center">9</td><td><b>InvokeAI</b></td><td>UIs and frontends</td><td align="right"><span class="ev-fact">29.1k</span></td><td><code>████</code></td></tr>
<tr><td align="center">10</td><td><b>Stable Diffusion 3</b></td><td>Open models</td><td align="right"><span class="ev-fact">27.3k</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Open models" : 174977
    "UIs and frontends" : 431417
    "Libraries" : 28609
    "Fine-tuning and LoRA" : 38806
    "Control and editing" : 65237
    "Upscaling and restoration" : 151923
    "ComfyUI node packs" : 41873
    "Serving and acceleration" : 48015
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-24-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-10-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-5-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-5-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-3-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-3-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it, and read the licence of any model weights separately from the code. Some weights use a non-commercial licence, a custom community licence with territorial limits, or CreativeML OpenRAIL. Mixed-licence repositories are also flagged in the entry text.

## Open models

Public model repositories and official inference code. Code licences and weight licences are often different; non-commercial, community and OpenRAIL terms are flagged in the entry text.

- [FLUX](https://github.com/black-forest-labs/flux) - Inference code and docs for the FLUX.1 image models. The repository code is Apache 2.0. The README states that FLUX.1 schnell weights are Apache 2.0, while FLUX.1 dev and FLUX.1 Fill dev use the FLUX.1-dev Non-Commercial License. This snapshot last saw a push on 2025-07-31. Stale: last push 2025-07-31, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/black-forest-labs/flux?style=flat-square&label=%E2%AD%90)
- [FLUX.2](https://github.com/black-forest-labs/flux2) - Inference code and docs for the FLUX.2 image models. The repository code is Apache 2.0. The README states that FLUX.2 klein 4B and 4B Base weights are Apache 2.0, while FLUX.2 dev and the 9B Klein variants use the FLUX Non-Commercial License. This snapshot last saw a push on 2026-03-12. ![Stars](https://img.shields.io/github/stars/black-forest-labs/flux2?style=flat-square&label=%E2%AD%90)
- [HiDream-I1](https://github.com/HiDream-ai/HiDream-I1) - Open image generation model, with a MIT licence on the repository. This snapshot last saw a push on 2025-07-16. Stale: last push 2025-07-16, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/HiDream-ai/HiDream-I1?style=flat-square&label=%E2%AD%90)
- [HunyuanImage 3.0](https://github.com/Tencent-Hunyuan/HunyuanImage-3.0) - Open image generation model from Tencent Hunyuan. The licence file is the Tencent Hunyuan Community License, a custom community licence that the file says does not apply in the European Union, the United Kingdom and South Korea. ![Stars](https://img.shields.io/github/stars/Tencent-Hunyuan/HunyuanImage-3.0?style=flat-square&label=%E2%AD%90)
- [Kolors](https://github.com/Kwai-Kolors/Kolors) - Open text-to-image model from Kwai. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2024-11-13. Stale: last push 2024-11-13, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Kwai-Kolors/Kolors?style=flat-square&label=%E2%AD%90)
- [Lumina-Image 2.0](https://github.com/Alpha-VLLM/Lumina-Image-2.0) - Open image generation model in the Lumina family, licensed under Apache 2.0. This snapshot last saw a push on 2026-05-22. ![Stars](https://img.shields.io/github/stars/Alpha-VLLM/Lumina-Image-2.0?style=flat-square&label=%E2%AD%90)
- [PixArt-alpha](https://github.com/PixArt-alpha/PixArt-alpha) - Open text-to-image diffusion transformer. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2024-10-31. Stale: last push 2024-10-31, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/PixArt-alpha/PixArt-alpha?style=flat-square&label=%E2%AD%90)
- [Qwen-Image](https://github.com/QwenLM/Qwen-Image) - Open image generation model in the Qwen family. The repository licence file is Apache 2.0. This snapshot last saw a push on 2026-02-10. ![Stars](https://img.shields.io/github/stars/QwenLM/Qwen-Image?style=flat-square&label=%E2%AD%90)
- [Sana](https://github.com/NVlabs/Sana) - Efficient generative models and training and inference tooling for image, video and world modelling, from NVIDIA labs. The repository licence file is Apache 2.0. ![Stars](https://img.shields.io/github/stars/NVlabs/Sana?style=flat-square&label=%E2%AD%90)
- [Stable Diffusion](https://github.com/CompVis/stable-diffusion) - Original Stable Diffusion text-to-image repository. The licence file is the CreativeML Open RAIL-M licence dated 22 August 2022, which is not an OSI licence. This snapshot last saw a push on 2022-11-16. Stale: last push 2024-06-18, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/CompVis/stable-diffusion?style=flat-square&label=%E2%AD%90)
- [Stable Diffusion 3](https://github.com/Stability-AI/generative-models) - Official Stability AI repository of generative-model code, including Stable Diffusion 3 and related releases. The repository licence file is MIT; check the licence of any model weights you download. The README also describes video and 4D models; dedicated video generation tools are listed in Awesome Craft VideoGen. This snapshot last saw a push on 2025-12-16. ![Stars](https://img.shields.io/github/stars/Stability-AI/generative-models?style=flat-square&label=%E2%AD%90)
- [Z-Image](https://github.com/Tongyi-MAI/Z-Image) - Image generation foundation model that the README describes as a single-stream diffusion transformer. The repository licence file is Apache 2.0. This snapshot last saw a push on 2026-02-09. ![Stars](https://img.shields.io/github/stars/Tongyi-MAI/Z-Image?style=flat-square&label=%E2%AD%90)

## UIs and frontends

Local desktop and web interfaces for running diffusion models. Some of these UIs are also listed in Awesome Craft Agents. Model checkpoints have their own licences.

- [ComfyUI](https://github.com/Comfy-Org/ComfyUI) - Node-based interface and backend for running diffusion and related image, video or audio workflows on your own GPU. Model checkpoints have their own licences. Also listed in Awesome Craft Agents. The repository was previously published as comfyanonymous/ComfyUI. ![Stars](https://img.shields.io/github/stars/Comfy-Org/ComfyUI?style=flat-square&label=%E2%AD%90)
- [Easy Diffusion](https://github.com/easydiffusion/easydiffusion) - Local installer and UI for running Stable Diffusion and related models. The licence file is an MIT-style licence. Model licences remain separate. ![Stars](https://img.shields.io/github/stars/easydiffusion/easydiffusion?style=flat-square&label=%E2%AD%90)
- [Fooocus](https://github.com/lllyasviel/Fooocus) - Simplified, local, diffusion-based image-generation UI. Check the repository licence and the licences of any model files you load. Also listed in Awesome Craft Agents. This snapshot last saw a push on 2025-09-02. ![Stars](https://img.shields.io/github/stars/lllyasviel/Fooocus?style=flat-square&label=%E2%AD%90)
- [InvokeAI](https://github.com/invoke-ai/InvokeAI) - Self-hosted creative toolkit for running diffusion models, with a professional-oriented UI. Model licences remain separate. Also listed in Awesome Craft Agents. ![Stars](https://img.shields.io/github/stars/invoke-ai/InvokeAI?style=flat-square&label=%E2%AD%90)
- [SD.Next](https://github.com/vladmandic/sdnext) - Maintained Automatic1111-style web UI for local Stable Diffusion and related models, also known as sdnext. Model licences remain separate. Also listed in Awesome Craft Agents. ![Stars](https://img.shields.io/github/stars/vladmandic/sdnext?style=flat-square&label=%E2%AD%90)
- [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) - Widely used Gradio web UI for Stable Diffusion and related models, often called AUTOMATIC1111. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2024-07-27. ![Stars](https://img.shields.io/github/stars/AUTOMATIC1111/stable-diffusion-webui?style=flat-square&label=%E2%AD%90)
- [Stable Diffusion WebUI Forge](https://github.com/lllyasviel/stable-diffusion-webui-forge) - Platform built on the AUTOMATIC1111 web UI, aimed at a faster and more optimized local workflow. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2025-06-26. Stale: last push 2025-07-31, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/lllyasviel/stable-diffusion-webui-forge?style=flat-square&label=%E2%AD%90)
- [SwarmUI](https://github.com/mcmonkeyprojects/SwarmUI) - Modular generative-AI UI and backend that can run local Stable Diffusion-family models and related workflows. The repository was previously published as Stability-AI/StableSwarmUI. ![Stars](https://img.shields.io/github/stars/mcmonkeyprojects/SwarmUI?style=flat-square&label=%E2%AD%90)

## Libraries

Libraries and portable inference code for running or sampling diffusion models. The Hugging Face Diffusers library is listed in Awesome Craft AI.

- [k-diffusion](https://github.com/crowsonkb/k-diffusion) - Karras and related diffusion sampling methods as a Python library, used by several local UIs and training tools. This snapshot last saw a push on 2026-02-12. ![Stars](https://img.shields.io/github/stars/crowsonkb/k-diffusion?style=flat-square&label=%E2%AD%90)
- [ml-stable-diffusion](https://github.com/apple-aiml-research/ml-stable-diffusion) - Stable Diffusion and related models running on Apple silicon, using Core ML. The repository was previously published as apple/ml-stable-diffusion. ![Stars](https://img.shields.io/github/stars/apple-aiml-research/ml-stable-diffusion?style=flat-square&label=%E2%AD%90)
- [stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp) - C/C++ inference for Stable Diffusion and related models, in the style of llama.cpp, including CPU and GPU backends. ![Stars](https://img.shields.io/github/stars/leejet/stable-diffusion.cpp?style=flat-square&label=%E2%AD%90)

## Fine-tuning and LoRA

Trainers and GUIs for fine-tuning diffusion models and training LoRA adapters.

- [AI Toolkit](https://github.com/ostris/ai-toolkit) - Training toolkit for diffusion models, including LoRA training for image and related model families. ![Stars](https://img.shields.io/github/stars/ostris/ai-toolkit?style=flat-square&label=%E2%AD%90)
- [kohya_ss](https://github.com/bmaltais/kohya_ss) - Gradio GUI around the kohya-ss sd-scripts trainers, used for LoRA, DreamBooth and related fine-tunes. This snapshot last saw a push on 2026-07-10. ![Stars](https://img.shields.io/github/stars/bmaltais/kohya_ss?style=flat-square&label=%E2%AD%90)
- [OneTrainer](https://github.com/Nerogar/OneTrainer) - Training tool for diffusion models, covering fine-tuning and LoRA-style methods, licensed under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/Nerogar/OneTrainer?style=flat-square&label=%E2%AD%90)
- [sd-scripts](https://github.com/kohya-ss/sd-scripts) - Training scripts for Stable Diffusion and related models, including LoRA, used as the backend for several trainer UIs. ![Stars](https://img.shields.io/github/stars/kohya-ss/sd-scripts?style=flat-square&label=%E2%AD%90)
- [SimpleTuner](https://github.com/bghira/SimpleTuner) - Training toolkit for diffusion models, licensed under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/bghira/SimpleTuner?style=flat-square&label=%E2%AD%90)

## Control and editing

Guidance and editing methods that condition a pretrained image model on structure, a reference image, lighting or identity. InstantID requires the informed consent of the person depicted.

- [ControlNet](https://github.com/lllyasviel/ControlNet) - Neural network structure that adds spatial conditioning, such as edges, depth or pose, to a pretrained diffusion model. This snapshot last saw a push on 2023-09-09. Stale: last push 2024-02-25, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/lllyasviel/ControlNet?style=flat-square&label=%E2%AD%90)
- [IC-Light](https://github.com/lllyasviel/IC-Light) - Tool for imposing consistent illumination on images, used with diffusion-based editing workflows. This snapshot last saw a push on 2025-02-20. Stale: last push 2025-02-20, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/lllyasviel/IC-Light?style=flat-square&label=%E2%AD%90)
- [InstantID](https://github.com/instantX-research/InstantID) - Identity-preserving image generation method that conditions a diffusion model on a reference face. Use only with the informed consent of the person depicted; it is listed because it is a widely used open adapter for existing image models, not as a face-swap or impersonation tool. The repository was previously published as InstantID/InstantID. This snapshot last saw a push on 2024-07-18. Stale: last push 2024-07-18, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/instantX-research/InstantID?style=flat-square&label=%E2%AD%90)
- [IP-Adapter](https://github.com/tencent-ailab/IP-Adapter) - Image-prompt adapter that conditions a pretrained text-to-image diffusion model on a reference image. This snapshot last saw a push on 2024-06-28. Stale: last push 2024-06-28, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/tencent-ailab/IP-Adapter?style=flat-square&label=%E2%AD%90)
- [T2I-Adapter](https://github.com/TencentARC/T2I-Adapter) - Lightweight adapter that adds additional guidance, such as sketches or pose, to a pretrained text-to-image model. GitHub reports no standard SPDX licence file. This snapshot last saw a push on 2023-10-20. Stale: last push 2024-06-21, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/TencentARC/T2I-Adapter?style=flat-square&label=%E2%AD%90)

## Upscaling and restoration

Super-resolution, face restoration and desktop upscalers used after image generation. Some restoration models use a non-commercial licence, and those cases are flagged in the entry text.

- [CodeFormer](https://github.com/sczhou/CodeFormer) - Robust face-restoration model for old or degraded photos and AI-generated faces. It is released under the S-Lab License 1.0, which permits non-commercial use and is not an OSI licence. This snapshot last saw a push on 2025-11-18. Stale: last push 2025-11-18, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/sczhou/CodeFormer?style=flat-square&label=%E2%AD%90)
- [GFPGAN](https://github.com/TencentARC/GFPGAN) - Practical face-restoration algorithm for real-world images. The licence file is Apache 2.0, except for listed third-party components. This snapshot last saw a push on 2024-04-02. Stale: last push 2024-07-26, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/TencentARC/GFPGAN?style=flat-square&label=%E2%AD%90)
- [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) - Image super-resolution and restoration tool for real-world photographs and artwork. This snapshot last saw a push on 2024-04-02. Stale: last push 2024-08-06, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/xinntao/Real-ESRGAN?style=flat-square&label=%E2%AD%90)
- [SwinIR](https://github.com/JingyunLiang/SwinIR) - Image restoration model based on the Swin Transformer, used for super-resolution, denoising and JPEG artefact reduction. This snapshot last saw a push on 2022-12-04. Stale: last push 2024-05-14, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/JingyunLiang/SwinIR?style=flat-square&label=%E2%AD%90)
- [Upscayl](https://github.com/upscayl/upscayl) - Desktop application for upscaling images with local AI models. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2026-03-27. ![Stars](https://img.shields.io/github/stars/upscayl/upscayl?style=flat-square&label=%E2%AD%90)

## ComfyUI node packs

Widely used custom-node packs that extend ComfyUI with managers, preprocessors, quantized-model loaders and workflow utilities. Video-oriented ComfyUI packs are listed in Awesome Craft VideoGen.

- [ComfyUI ControlNet Aux](https://github.com/Fannovel16/comfyui_controlnet_aux) - ComfyUI nodes that generate ControlNet preprocessors such as edges, depth and pose from an input image. ![Stars](https://img.shields.io/github/stars/Fannovel16/comfyui_controlnet_aux?style=flat-square&label=%E2%AD%90)
- [ComfyUI Custom Scripts](https://github.com/pythongosssss/ComfyUI-Custom-Scripts) - Collection of quality-of-life nodes and interface tweaks for ComfyUI. This snapshot last saw a push on 2026-02-12. ![Stars](https://img.shields.io/github/stars/pythongosssss/ComfyUI-Custom-Scripts?style=flat-square&label=%E2%AD%90)
- [ComfyUI GGUF](https://github.com/city96/ComfyUI-GGUF) - ComfyUI nodes for running GGUF-quantized diffusion models. This snapshot last saw a push on 2026-01-12. ![Stars](https://img.shields.io/github/stars/city96/ComfyUI-GGUF?style=flat-square&label=%E2%AD%90)
- [ComfyUI Impact Pack](https://github.com/ltdrdata/ComfyUI-Impact-Pack) - ComfyUI node pack for detection, segmentation and detail workflows commonly used with character and object editing. ![Stars](https://img.shields.io/github/stars/ltdrdata/ComfyUI-Impact-Pack?style=flat-square&label=%E2%AD%90)
- [ComfyUI IPAdapter plus](https://github.com/cubiq/ComfyUI_IPAdapter_plus) - ComfyUI nodes for running IP-Adapter style and identity transfer. This snapshot last saw a push on 2025-04-14. Stale: last push 2025-04-14, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/cubiq/ComfyUI_IPAdapter_plus?style=flat-square&label=%E2%AD%90)
- [ComfyUI Manager](https://github.com/Comfy-Org/ComfyUI-Manager) - Extension manager for installing, updating and disabling ComfyUI custom nodes. The repository was previously published as ltdrdata/ComfyUI-Manager. ![Stars](https://img.shields.io/github/stars/Comfy-Org/ComfyUI-Manager?style=flat-square&label=%E2%AD%90)
- [rgthree-comfy](https://github.com/rgthree/rgthree-comfy) - ComfyUI node pack of workflow utilities, including switches, reroutes and progress helpers. ![Stars](https://img.shields.io/github/stars/rgthree/rgthree-comfy?style=flat-square&label=%E2%AD%90)

## Serving and acceleration

Attention, quantization, caching and distributed-inference projects used to run image and video diffusion models faster. Some of these libraries also appear in video-generation workflows.

- [flash-attention](https://github.com/Dao-AILab/flash-attention) - Fast, memory-efficient exact attention implementation, used as an acceleration backend by many diffusion trainers and UIs. ![Stars](https://img.shields.io/github/stars/Dao-AILab/flash-attention?style=flat-square&label=%E2%AD%90)
- [nunchaku](https://github.com/nunchux-ai/nunchaku) - Quantization and inference engine for diffusion models, aimed at faster local inference. The repository was previously published as mit-han-lab/nunchaku and nunchaku-tech/nunchaku. ![Stars](https://img.shields.io/github/stars/nunchux-ai/nunchaku?style=flat-square&label=%E2%AD%90)
- [SageAttention](https://github.com/thu-ml/SageAttention) - Efficient attention implementation used to accelerate diffusion and related model inference. This snapshot last saw a push on 2026-01-17. ![Stars](https://img.shields.io/github/stars/thu-ml/SageAttention?style=flat-square&label=%E2%AD%90)
- [TeaCache](https://github.com/ali-vilab/TeaCache) - Caching method that skips redundant diffusion steps to speed up image and video generation. This snapshot last saw a push on 2025-06-08. Stale: last push 2025-06-08, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/ali-vilab/TeaCache?style=flat-square&label=%E2%AD%90)
- [xDiT](https://github.com/xdit-project/xDiT) - Distributed inference engine for diffusion transformers, used to scale image and video generation across GPUs. ![Stars](https://img.shields.io/github/stars/xdit-project/xDiT?style=flat-square&label=%E2%AD%90)
- [xFormers](https://github.com/facebookresearch/xformers) - Library of memory-efficient attention and transformer building blocks, widely used to accelerate local Stable Diffusion UIs. The licence file is the BSD 3-Clause licence. ![Stars](https://img.shields.io/github/stars/facebookresearch/xformers?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video tools, including editors, code-based video such as Remotion, FFmpeg, subtitles and screen recording.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-ImageGen&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-ImageGen&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
