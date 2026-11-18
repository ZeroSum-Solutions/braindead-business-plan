#!/bin/zsh
P=~/projects/zs-agent-business; A=$P/plans/audit; cd $P
codex exec -m gpt-6.1-sol -c model_reasoning_effort=xhigh -c service_tier=priority -s read-only -C $P "$(cat $A/brief.txt)" < /dev/null > $A/sol.txt 2> $A/sol.err &
S=$!
agy --dangerously-skip-permissions --sandbox --model gemini-4-carbon-high --effort high -p "$(cat $A/brief.txt)" < /dev/null > $A/carbon.txt 2> $A/carbon.err &
C=$!
wait $S; echo "sol exit $?" >> $A/status.txt
wait $C; echo "carbon exit $?" >> $A/status.txt
cat > $A/refine-brief.txt <<EOR
You are refining a plan. Write the refined plan to plans/v2-fable-refined-plan.md (create that one file only; do NOT modify plans/v1-original-plan.md).
Inputs: plans/v1-original-plan.md (original), plans/audit/sol.txt (GPT-6.1 Sol audit), plans/audit/carbon.txt (Gemini 4 Carbon audit), research/01-mcp-discovery/design-mcp-research/START-HERE.md, and research/02-meeting-questions/answers.md if it exists.
Verify each audit finding against the plan and evidence; adopt the real ones, reject the rest. Keep the same section structure. Add at the top: "Changes from v1" (each change -> the finding that caused it) and "Rejected findings" (with why). Plain short sentences, active voice. Keep concrete done-checks. Then stop.
EOR
claude -p --model claude-fable-5-2 --effort high --permission-mode acceptEdits --allowedTools "Read,Write,Glob,Grep" "$(cat $A/refine-brief.txt)" < /dev/null > $A/fable.txt 2> $A/fable.err
echo "fable exit $?" >> $A/status.txt
