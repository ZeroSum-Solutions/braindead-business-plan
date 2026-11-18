<!-- SOURCE_URL: https://salt-nlp.github.io/Design2Code/ -->
<!-- TITLE: Design2Code: How Far Are We From Automating Front-End Engineering -->
<!-- PAGE_DATE:  -->
<!-- FETCHED_VIA: crawl4ai-local -->
<!-- HTTP_STATUS: 200 -->

# Design2Code: How Far Are We From Automating Front-End Engineering
[Chenglei Si*](https://noviscl.github.io/)1, [Yanzhe Zhang*](https://stevenyzzhang.github.io/website/)2, [Zhengyuan Yang](https://zyang-ur.github.io/)3, [Ruibo Liu](https://www.cs.dartmouth.edu/~rbliu/)4,  [Diyi Yang](https://cs.stanford.edu/~diyiy/)1
1Stanford University, 2Georgia Tech, 3Microsoft, 4Google DeepMind
![](https://salt-nlp.github.io/Design2Code/static/images/stanford-university-logo-2.png) ![](https://salt-nlp.github.io/Design2Code/static/images/GeorgiaTech_RGB.png)
![](https://salt-nlp.github.io/Design2Code/static/images/Microsoft_logo.svg) ![](https://salt-nlp.github.io/Design2Code/static/images/DeepMind_new_logo.png)
[ Paper ](https://arxiv.org/abs/2403.03163) [ Code ](https://github.com/NoviScl/Design2Code) [ Data ](https://huggingface.co/datasets/SALT-NLP/Design2Code)
## Abstract
Generative AI has made rapid advancements in recent years, achieving unprecedented capabilities in multimodal understanding and code generation. This enabled a brand new paradigm of front-end development, where multimodal LLMs can potentially **convert visual designs into code implementations directly** , thus automating the front-end engineering pipeline. In this work, we provide the first systematic study on this visual design to code implementation task (dubbed as Design2Code). We manually curate a benchmark of 484 real-world webpages as test cases and develop a set of automatic evaluation metrics to assess how well current multimodal LLMs can generate the code implementations that directly render into the given reference webpages, given the screenshots as input. We develop a suit of multimodal prompting methods and show their effectiveness on GPT-4V and Gemini Vision Pro. We also finetune an **open-source Design2Code-18B model that successfully matches the performance of Gemini Pro Vision**. Both human evaluation and automatic metrics show that GPT-4V is the clear winner on this task, where annotators think GPT-4V generated webpages can replace the original reference webpages in **49%** cases in terms of visual appearance and content; and perhaps surprisingly, in **64%** cases GPT-4V generated webpages are considered better than even the original reference webpages. Our fine-grained break-down metrics indicate that open-source models mostly lag in recalling visual elements from the input webpages and in generating correct layout designs, while aspects like text content and coloring can be drastically improved with proper finetuning. 
## Test Set Examples
We show some examples from our benchmark (for evaluation purpose; bottow two rows) in comparison with the synthetic data created by Huggingface (for training purpose; first row). Our benchmark contains diverse real-world webpages with varying levels of complexities. (Image files are replaced with a placeholder blue box.)
![Example image.](https://salt-nlp.github.io/Design2Code/static/images/test_examples_compare.png)
## Benchmark Performance: Automatic Metrics
For automatic evaluation, we consider high-level visual similarity (CLIP) and low-level element matching (block-match, text, position, color). We compare all the benchmarked models along these different dimensions.
![Example image.](https://salt-nlp.github.io/Design2Code/static/images/radar.png)
## Benchmark Performance: Human Evaluation
We recruit human annotators to judge pairwise model output preference. The Win/Tie/Lose rate against the baseline (Gemini Pro Vision Direct Prompting). We sample 100 examples and ask 5 annotators for each pair of comparison, and we take the majority vote on each example.
![Example image.](https://salt-nlp.github.io/Design2Code/static/images/human_eval_win_rate.png)
## Model Comparison Examples
We present some case study examples to compare between different prompting methods and different models.
![Example image.](https://salt-nlp.github.io/Design2Code/static/images/text_augmentation_example.png) ![Example image.](https://salt-nlp.github.io/Design2Code/static/images/self_revision_examples.png) ![Example image.](https://salt-nlp.github.io/Design2Code/static/images/open_source_models.png)
## Additional GPT-4V Generation Examples
We present more examples of GPT-4V generated webpages in comparison with the original reference webpages. The original designs are on the left and the GPT-4V generated webpages are on the right. You can judge for yourself whether GPT-4V is ready to automate building webpages.
![](https://salt-nlp.github.io/Design2Code/static/images/testset_full_2.png)
![](https://salt-nlp.github.io/Design2Code/static/images/gpt4v_visual_revision_prompting_2.png)
![](https://salt-nlp.github.io/Design2Code/static/images/testset_full_13.png)
![](https://salt-nlp.github.io/Design2Code/static/images/gpt4v_visual_revision_prompting_13.png)
![](https://salt-nlp.github.io/Design2Code/static/images/testset_full_28.png)
![](https://salt-nlp.github.io/Design2Code/static/images/gpt4v_visual_revision_prompting_28.png)
![](https://salt-nlp.github.io/Design2Code/static/images/testset_full_33.png)
![](https://salt-nlp.github.io/Design2Code/static/images/gpt4v_visual_revision_prompting_33.png)
![](https://salt-nlp.github.io/Design2Code/static/images/testset_full_61.png)
![](https://salt-nlp.github.io/Design2Code/static/images/gpt4v_visual_revision_prompting_61.png)
![](https://salt-nlp.github.io/Design2Code/static/images/testset_full_89.png)
![](https://salt-nlp.github.io/Design2Code/static/images/gpt4v_visual_revision_prompting_89.png)
## BibTeX

```
@misc{si2024design2code,
      title={Design2Code: How Far Are We From Automating Front-End Engineering?},
      author={Chenglei Si and Yanzhe Zhang and Zhengyuan Yang and Ruibo Liu and Diyi Yang},
      year={2024},
      eprint={2403.03163},
      archivePrefix={arXiv},
      primaryClass={cs.CL}
  }
```

## Usage and License Notices
The data, code and model checkpoint are intended and licensed for research use only. Please do not use them for any malicious purposes. 
The benchmark is built on top of the C4 dataset, under the ODC Attribution License (ODC-By). 
This website is licensed under a [Creative Commons Attribution-ShareAlike 4.0 International License](http://creativecommons.org/licenses/by-sa/4.0/). 
This source code of this website is borrowed from [Nerfies](https://github.com/nerfies/nerfies.github.io). 
