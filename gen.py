#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-17"
ACTIVE_SINCE = "2026-10-18"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video tools, including editors, code-based video such as Remotion, FFmpeg, subtitles and screen recording.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft ImageGen"
SLUG = "Awesome-Craft-ImageGen"
TAGLINE = "A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration."
SVG = "craft-imagegen.svg"
SVG_ALT = "Pixel-art workshop with a canvas on a stand, a node-graph desk and an upscale board on a workbench, labelled CRAFT IMAGEGEN"
LEAD = (
    "Open-source tools can now cover a large part of a local image-generation workflow: "
    "open model repositories, desktop and web UIs, training and LoRA tools, ControlNet-style "
    "guidance and editing, upscaling and restoration, ComfyUI node packs, and serving or "
    "acceleration libraries. The Hugging Face Diffusers library is listed in Awesome Craft AI, "
    "not here. Video generation models and workflows are listed in Awesome Craft VideoGen. "
    "Video editors, FFmpeg, Remotion, subtitles and screen recording are listed in Awesome Craft Video. "
    "Traditional photo editors are listed in Awesome Craft Creative. Some of the UIs below also "
    "appear in Awesome Craft Agents. This list does not include NSFW-focused tools, or deepfake "
    "and face-swap tools built for impersonation. InstantID is a widely used identity-preserving "
    "adapter and is listed with a consent requirement. Every GitHub entry below was checked on "
    "2026-11-17. Check each project's code licence and, separately, the licence of any model "
    "weights you download. Some model weights use a non-commercial licence, a custom community "
    "licence or OpenRAIL; those cases are flagged in the entry text."
)
LICENCE_NOTE = (
    "Read each project licence before you use it, and read the licence of any model weights "
    "separately from the code. Some weights use a non-commercial licence, a custom community "
    "licence with territorial limits, or CreativeML OpenRAIL. Mixed-licence repositories are "
    "also flagged in the entry text."
)

C = [
    (
        "Open models",
        None,
        [
            (
                "FLUX",
                "black-forest-labs/flux",
                "Inference code and docs for the FLUX.1 image models. The repository code is Apache 2.0. The README states that FLUX.1 schnell weights are Apache 2.0, while FLUX.1 dev and FLUX.1 Fill dev use the FLUX.1-dev Non-Commercial License. This snapshot last saw a push on 2025-07-31.",
            ),
            (
                "FLUX.2",
                "black-forest-labs/flux2",
                "Inference code and docs for the FLUX.2 image models. The repository code is Apache 2.0. The README states that FLUX.2 klein 4B and 4B Base weights are Apache 2.0, while FLUX.2 dev and the 9B Klein variants use the FLUX Non-Commercial License. This snapshot last saw a push on 2026-03-12.",
            ),
            (
                "HiDream-I1",
                "HiDream-ai/HiDream-I1",
                "Open image generation model, with a MIT licence on the repository. This snapshot last saw a push on 2025-07-16.",
            ),
            (
                "HunyuanImage 3.0",
                "Tencent-Hunyuan/HunyuanImage-3.0",
                "Open image generation model from Tencent Hunyuan. The licence file is the Tencent Hunyuan Community License, a custom community licence that the file says does not apply in the European Union, the United Kingdom and South Korea.",
            ),
            (
                "Kolors",
                "Kwai-Kolors/Kolors",
                "Open text-to-image model from Kwai. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2024-11-13.",
            ),
            (
                "Lumina-Image 2.0",
                "Alpha-VLLM/Lumina-Image-2.0",
                "Open image generation model in the Lumina family, licensed under Apache 2.0. This snapshot last saw a push on 2026-05-22.",
            ),
            (
                "PixArt-alpha",
                "PixArt-alpha/PixArt-alpha",
                "Open text-to-image diffusion transformer. The repository licence file is Apache 2.0; check the licence of any model weights you download. This snapshot last saw a push on 2024-10-31.",
            ),
            (
                "Qwen-Image",
                "QwenLM/Qwen-Image",
                "Open image generation model in the Qwen family. The repository licence file is Apache 2.0. This snapshot last saw a push on 2026-02-10.",
            ),
            (
                "Sana",
                "NVlabs/Sana",
                "Efficient generative models and training and inference tooling for image, video and world modelling, from NVIDIA labs. The repository licence file is Apache 2.0.",
            ),
            (
                "Stable Diffusion",
                "CompVis/stable-diffusion",
                "Original Stable Diffusion text-to-image repository. The licence file is the CreativeML Open RAIL-M licence dated 22 August 2022, which is not an OSI licence. This snapshot last saw a push on 2022-11-16.",
            ),
            (
                "Stable Diffusion 3",
                "Stability-AI/generative-models",
                "Official Stability AI repository of generative-model code, including Stable Diffusion 3 and related releases. The repository licence file is MIT; check the licence of any model weights you download. The README also describes video and 4D models; dedicated video generation tools are listed in Awesome Craft VideoGen. This snapshot last saw a push on 2025-12-16.",
            ),
            (
                "Z-Image",
                "Tongyi-MAI/Z-Image",
                "Image generation foundation model that the README describes as a single-stream diffusion transformer. The repository licence file is Apache 2.0. This snapshot last saw a push on 2026-02-09.",
            ),
        ],
    ),
    (
        "UIs and frontends",
        None,
        [
            (
                "ComfyUI",
                "Comfy-Org/ComfyUI",
                "Node-based interface and backend for running diffusion and related image, video or audio workflows on your own GPU. Model checkpoints have their own licences. Also listed in Awesome Craft Agents. The repository was previously published as comfyanonymous/ComfyUI.",
            ),
            (
                "Easy Diffusion",
                "easydiffusion/easydiffusion",
                "Local installer and UI for running Stable Diffusion and related models. The licence file is an MIT-style licence. Model licences remain separate.",
            ),
            (
                "Fooocus",
                "lllyasviel/Fooocus",
                "Simplified, local, diffusion-based image-generation UI. Check the repository licence and the licences of any model files you load. Also listed in Awesome Craft Agents. This snapshot last saw a push on 2025-09-02.",
            ),
            (
                "InvokeAI",
                "invoke-ai/InvokeAI",
                "Self-hosted creative toolkit for running diffusion models, with a professional-oriented UI. Model licences remain separate. Also listed in Awesome Craft Agents.",
            ),
            (
                "SD.Next",
                "vladmandic/sdnext",
                "Maintained Automatic1111-style web UI for local Stable Diffusion and related models, also known as sdnext. Model licences remain separate. Also listed in Awesome Craft Agents.",
            ),
            (
                "Stable Diffusion WebUI",
                "AUTOMATIC1111/stable-diffusion-webui",
                "Widely used Gradio web UI for Stable Diffusion and related models, often called AUTOMATIC1111. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2024-07-27.",
            ),
            (
                "Stable Diffusion WebUI Forge",
                "lllyasviel/stable-diffusion-webui-forge",
                "Platform built on the AUTOMATIC1111 web UI, aimed at a faster and more optimized local workflow. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2025-06-26.",
            ),
            (
                "SwarmUI",
                "mcmonkeyprojects/SwarmUI",
                "Modular generative-AI UI and backend that can run local Stable Diffusion-family models and related workflows. The repository was previously published as Stability-AI/StableSwarmUI.",
            ),
        ],
    ),
    (
        "Libraries",
        None,
        [
            (
                "k-diffusion",
                "crowsonkb/k-diffusion",
                "Karras and related diffusion sampling methods as a Python library, used by several local UIs and training tools. This snapshot last saw a push on 2026-02-12.",
            ),
            (
                "ml-stable-diffusion",
                "apple-aiml-research/ml-stable-diffusion",
                "Stable Diffusion and related models running on Apple silicon, using Core ML. The repository was previously published as apple/ml-stable-diffusion.",
            ),
            (
                "stable-diffusion.cpp",
                "leejet/stable-diffusion.cpp",
                "C/C++ inference for Stable Diffusion and related models, in the style of llama.cpp, including CPU and GPU backends.",
            ),
        ],
    ),
    (
        "Fine-tuning and LoRA",
        None,
        [
            (
                "AI Toolkit",
                "ostris/ai-toolkit",
                "Training toolkit for diffusion models, including LoRA training for image and related model families.",
            ),
            (
                "kohya_ss",
                "bmaltais/kohya_ss",
                "Gradio GUI around the kohya-ss sd-scripts trainers, used for LoRA, DreamBooth and related fine-tunes. This snapshot last saw a push on 2026-07-10.",
            ),
            (
                "OneTrainer",
                "Nerogar/OneTrainer",
                "Training tool for diffusion models, covering fine-tuning and LoRA-style methods, licensed under AGPL-3.0.",
            ),
            (
                "sd-scripts",
                "kohya-ss/sd-scripts",
                "Training scripts for Stable Diffusion and related models, including LoRA, used as the backend for several trainer UIs.",
            ),
            (
                "SimpleTuner",
                "bghira/SimpleTuner",
                "Training toolkit for diffusion models, licensed under AGPL-3.0.",
            ),
        ],
    ),
    (
        "Control and editing",
        None,
        [
            (
                "ControlNet",
                "lllyasviel/ControlNet",
                "Neural network structure that adds spatial conditioning, such as edges, depth or pose, to a pretrained diffusion model. This snapshot last saw a push on 2023-09-09.",
            ),
            (
                "IC-Light",
                "lllyasviel/IC-Light",
                "Tool for imposing consistent illumination on images, used with diffusion-based editing workflows. This snapshot last saw a push on 2025-02-20.",
            ),
            (
                "InstantID",
                "instantX-research/InstantID",
                "Identity-preserving image generation method that conditions a diffusion model on a reference face. Use only with the informed consent of the person depicted; it is listed because it is a widely used open adapter for existing image models, not as a face-swap or impersonation tool. The repository was previously published as InstantID/InstantID. This snapshot last saw a push on 2024-07-18.",
            ),
            (
                "IP-Adapter",
                "tencent-ailab/IP-Adapter",
                "Image-prompt adapter that conditions a pretrained text-to-image diffusion model on a reference image. This snapshot last saw a push on 2024-06-28.",
            ),
            (
                "T2I-Adapter",
                "TencentARC/T2I-Adapter",
                "Lightweight adapter that adds additional guidance, such as sketches or pose, to a pretrained text-to-image model. GitHub reports no standard SPDX licence file. This snapshot last saw a push on 2023-10-20.",
            ),
        ],
    ),
    (
        "Upscaling and restoration",
        None,
        [
            (
                "CodeFormer",
                "sczhou/CodeFormer",
                "Robust face-restoration model for old or degraded photos and AI-generated faces. It is released under the S-Lab License 1.0, which permits non-commercial use and is not an OSI licence. This snapshot last saw a push on 2025-11-18.",
            ),
            (
                "GFPGAN",
                "TencentARC/GFPGAN",
                "Practical face-restoration algorithm for real-world images. The licence file is Apache 2.0, except for listed third-party components. This snapshot last saw a push on 2024-04-02.",
            ),
            (
                "Real-ESRGAN",
                "xinntao/Real-ESRGAN",
                "Image super-resolution and restoration tool for real-world photographs and artwork. This snapshot last saw a push on 2024-04-02.",
            ),
            (
                "SwinIR",
                "JingyunLiang/SwinIR",
                "Image restoration model based on the Swin Transformer, used for super-resolution, denoising and JPEG artefact reduction. This snapshot last saw a push on 2022-12-04.",
            ),
            (
                "Upscayl",
                "upscayl/upscayl",
                "Desktop application for upscaling images with local AI models. The repository is licensed under AGPL-3.0. This snapshot last saw a push on 2026-03-27.",
            ),
        ],
    ),
    (
        "ComfyUI node packs",
        None,
        [
            (
                "ComfyUI ControlNet Aux",
                "Fannovel16/comfyui_controlnet_aux",
                "ComfyUI nodes that generate ControlNet preprocessors such as edges, depth and pose from an input image.",
            ),
            (
                "ComfyUI Custom Scripts",
                "pythongosssss/ComfyUI-Custom-Scripts",
                "Collection of quality-of-life nodes and interface tweaks for ComfyUI. This snapshot last saw a push on 2026-02-12.",
            ),
            (
                "ComfyUI GGUF",
                "city96/ComfyUI-GGUF",
                "ComfyUI nodes for running GGUF-quantized diffusion models. This snapshot last saw a push on 2026-01-12.",
            ),
            (
                "ComfyUI Impact Pack",
                "ltdrdata/ComfyUI-Impact-Pack",
                "ComfyUI node pack for detection, segmentation and detail workflows commonly used with character and object editing.",
            ),
            (
                "ComfyUI IPAdapter plus",
                "cubiq/ComfyUI_IPAdapter_plus",
                "ComfyUI nodes for running IP-Adapter style and identity transfer. This snapshot last saw a push on 2025-04-14.",
            ),
            (
                "ComfyUI Manager",
                "Comfy-Org/ComfyUI-Manager",
                "Extension manager for installing, updating and disabling ComfyUI custom nodes. The repository was previously published as ltdrdata/ComfyUI-Manager.",
            ),
            (
                "rgthree-comfy",
                "rgthree/rgthree-comfy",
                "ComfyUI node pack of workflow utilities, including switches, reroutes and progress helpers.",
            ),
        ],
    ),
    (
        "Serving and acceleration",
        None,
        [
            (
                "flash-attention",
                "Dao-AILab/flash-attention",
                "Fast, memory-efficient exact attention implementation, used as an acceleration backend by many diffusion trainers and UIs.",
            ),
            (
                "nunchaku",
                "nunchux-ai/nunchaku",
                "Quantization and inference engine for diffusion models, aimed at faster local inference. The repository was previously published as mit-han-lab/nunchaku and nunchaku-tech/nunchaku.",
            ),
            (
                "SageAttention",
                "thu-ml/SageAttention",
                "Efficient attention implementation used to accelerate diffusion and related model inference. This snapshot last saw a push on 2026-01-17.",
            ),
            (
                "TeaCache",
                "ali-vilab/TeaCache",
                "Caching method that skips redundant diffusion steps to speed up image and video generation. This snapshot last saw a push on 2025-06-08.",
            ),
            (
                "xDiT",
                "xdit-project/xDiT",
                "Distributed inference engine for diffusion transformers, used to scale image and video generation across GPUs.",
            ),
            (
                "xFormers",
                "facebookresearch/xformers",
                "Library of memory-efficient attention and transformer building blocks, widely used to accelerate local Stable Diffusion UIs. The licence file is the BSD 3-Clause licence.",
            ),
        ],
    ),
]

INTRO = {
    "Open models": "Public model repositories and official inference code. Code licences and weight licences are often different; non-commercial, community and OpenRAIL terms are flagged in the entry text.\n",
    "UIs and frontends": "Local desktop and web interfaces for running diffusion models. Some of these UIs are also listed in Awesome Craft Agents. Model checkpoints have their own licences.\n",
    "Libraries": "Libraries and portable inference code for running or sampling diffusion models. The Hugging Face Diffusers library is listed in Awesome Craft AI.\n",
    "Fine-tuning and LoRA": "Trainers and GUIs for fine-tuning diffusion models and training LoRA adapters.\n",
    "Control and editing": "Guidance and editing methods that condition a pretrained image model on structure, a reference image, lighting or identity. InstantID requires the informed consent of the person depicted.\n",
    "Upscaling and restoration": "Super-resolution, face restoration and desktop upscalers used after image generation. Some restoration models use a non-commercial licence, and those cases are flagged in the entry text.\n",
    "ComfyUI node packs": "Widely used custom-node packs that extend ComfyUI with managers, preprocessors, quantized-model loaders and workflow utilities. Video-oriented ComfyUI packs are listed in Awesome Craft VideoGen.\n",
    "Serving and acceleration": "Attention, quantization, caching and distributed-inference projects used to run image and video diffusion models faster. Some of these libraries also appear in video-generation workflows.\n",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
