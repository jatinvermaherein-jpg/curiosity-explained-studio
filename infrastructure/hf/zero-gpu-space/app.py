#!/usr/bin/env python3
"""studio-forge-gpu — Hugging Face ZeroGPU Gradio Space (FREE tier, quota-aware).

Free accounts: up to 2 Gradio Spaces on ZeroGPU, ~5 GPU-min/day (account must be in
good standing: verified email + older than 30 days). GPU work is wrapped with a daily
budget counter that raises a loud error instead of silently failing. CPU code between
GPU calls is ordinary Gradio serving. NO billing anywhere.
"""
import os
import time

import gradio as gr
import spaces

GPU_BUDGET_S = float(os.environ.get('GPU_BUDGET_S', 260))  # ~4.3 min, under the free quota
_used = [0.0]  # LIMITATION (Builder Brief P1-6): process-local, resets on restart/worker
               # swap, charged AFTER execution — cannot prevent an overrun. This is a
               # courtesy counter, not a hard quota; the platform enforces the real one.


def _charge(dt: float) -> None:
    _used[0] += dt
    if _used[0] > GPU_BUDGET_S:
        raise gr.Error(f'GPU quota for this Space exhausted ({_used[0]:.0f}s used). '
                       'Free ZeroGPU resets daily — retry tomorrow or split batches.')


def _usage() -> str:
    return f'gpu-seconds used today on this Space: {_used[0]:.1f} / {GPU_BUDGET_S:.0f}'


@spaces.GPU
def upscale(img):
    # Builder Brief P1-6 (2026-12-20): this was a PLACEHOLDER that silently returned the
    # input while CHARGING GPU quota. Honest state: NOT IMPLEMENTED — disabled, charges
    # nothing. Swap in a real ESRGAN/SDXL-refiner call here before re-enabling.
    raise gr.Error('upscale is NOT IMPLEMENTED (placeholder disabled 2026-12-20) — use generate().')


@spaces.GPU
def generate(prompt: str):
    t0 = time.time()
    try:
        import torch
        from diffusers import AutoPipelineForText2Image
        pipe = AutoPipelineForText2Image.from_pretrained(
            'stabilityai/sdxl-turbo', torch_dtype=torch.float16).to('cuda')
        img = pipe(prompt, num_inference_steps=2, guidance_scale=0.0).images[0]
    except Exception as e:
        raise gr.Error(f'generation unavailable: {e}')
    _charge(time.time() - t0)
    return img, _usage()


with gr.Blocks(title='studio-forge-gpu') as demo:
    gr.Markdown('# studio-forge-gpu — ZeroGPU (free quota, no billing)\n'
                'Asset-Foundry GPU bursts. Quota-aware: loud failure past budget.')
    with gr.Tab('upscale'):
        i1 = gr.Image(type='pil', label='input')
        b1 = gr.Button('upscale')
        o1 = gr.Image(type='pil', label='output')
        s1 = gr.Textbox(label='gpu usage')
        b1.click(upscale, inputs=[i1], outputs=[o1, s1], api_name='upscale')
    with gr.Tab('generate'):
        p2 = gr.Textbox(label='prompt')
        b2 = gr.Button('generate')
        o2 = gr.Image(type='pil', label='output')
        s2 = gr.Textbox(label='gpu usage')
        b2.click(generate, inputs=[p2], outputs=[o2, s2], api_name='generate')

if __name__ == '__main__':
    demo.launch()
