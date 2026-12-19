import sys, os
sys.path.insert(0, "/home/user/Jaden/bounce/tools")
import thumb
thumb.OUT = "/tmp/claude-0/s/453182484413/scratchpad/thumbs"
CH = {
 "p2_nora": dict(avatar="nora", face="scream", pose="both_arms_up", yaw=5),
 "p2_leo": dict(avatar="red", face="shock", pose="hands_on_face", yaw=-20),
 "p2_jax": dict(avatar="jax", face="evil", pose="arms_crossed", yaw=15),
 "p1_leo": dict(avatar="red", face="shock", pose="hands_on_head", yaw=-15),
 "p1_mayor": dict(avatar="mayor", face="scream", pose="both_arms_up", yaw=10),
}
st, order = thumb.bake(CH)
thumb.run_blender(dict(mode="render", chars=st, joint_order=order, out=thumb.OUT, res=1800, samples=24, engine="eevee"))
