#!/bin/bash
# Epstein shorts: setup + phase A (stops at keys gate) or phase B.  usage: shorts_run.sh A|B
cd /workspace
PH=$1
SH="short1 short2 short4 short5"
declare -A PICK=( [short1]='{"0":2,"1":3,"2":5,"3":2}' [short2]='{"0":0,"1":1,"2":6,"3":1}' [short4]='{}' [short5]='{"0":1}' )
if [ "$PH" = A ]; then
  M=/workspace/ComfyUI/models
  W=https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files
  Q=https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files
  while read d u; do
    mkdir -p $M/$d; f=$M/$d/$(basename $u)
    [ -s "$f" ] || wget -q -c -O "$f" "$u" &
  done <<EOF
diffusion_models $W/diffusion_models/wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors
diffusion_models $W/diffusion_models/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors
text_encoders $W/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors
vae $W/vae/wan_2.1_vae.safetensors
loras $W/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors
loras $W/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors
diffusion_models $Q/diffusion_models/qwen_image_fp8_e4m3fn.safetensors
text_encoders $Q/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors
vae $Q/vae/qwen_image_vae.safetensors
loras https://huggingface.co/lightx2v/Qwen-Image-Lightning/resolve/main/Qwen-Image-Lightning-8steps-V1.0.safetensors
checkpoints https://huggingface.co/Comfy-Org/ACE-Step_ComfyUI_repackaged/resolve/main/all_in_one/ace_step_v1_3.5b.safetensors
EOF
  pip install -q kokoro soundfile 2>&1 | tail -2
  (command -v espeak-ng >/dev/null || (apt-get update -qq && apt-get install -y -qq espeak-ng >/dev/null)) 2>&1 | tail -1
  wait; echo MODELS_DONE; ls -la $M/*/ | grep safetensors
  curl -s -X POST http://127.0.0.1:18188/api/refresh >/dev/null 2>&1
fi
for V in $SH; do
  D=/workspace/vs/$V; mkdir -p $D /workspace/vs_out/$V
  cp avs/src/engine.py $D/engine.py; cp avs/src/story_$V.py $D/story.py
  export DOCW=/workspace/vs_work/$V DOCOUT=/workspace/vs_out/$V KEYPFX=${V}_k
  cd $D
  if [ "$PH" = A ]; then
    for s in fonts tts; do echo "== $V $s"; python engine.py $s || echo "FAIL $V $s"; done
    echo "== $V commons"; python engine.py commons "${PICK[$V]}" || echo "FAIL $V commons"
    for s in music keys; do echo "== $V $s"; python engine.py $s || echo "FAIL $V $s"; done
  else
    for s in vids render assemble meta vertical qc; do echo "== $V $s"; python engine.py $s || echo "FAIL $V $s"; done
  fi
  cd /workspace
done
echo "PHASE $PH DONE"
