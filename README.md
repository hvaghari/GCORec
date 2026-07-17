\# GCORec: Group Attention for Collaborative Filtering with Sequential Feedback and Context-Aware Attributes



Official TensorFlow implementation of the paper:



\*\*Group Attention for Collaborative Filtering with Sequential Feedback and Context-Aware Attributes\*\*



Published in \*\*Scientific Reports (Nature Portfolio), 2025\*\*



\---



\## Overview



GCORec is a context-aware sequential recommendation framework that jointly models:



\- Sequential user feedback

\- Context-aware item attributes

\- Long-term user preferences

\- Short-term user interests

\- Group Attention mechanism



The proposed model improves recommendation accuracy by learning collaborative representations while effectively capturing users' dynamic interests.



\---



\## Framework



<p align="center">

<img src="figures/framework.png" width="900">

</p>



\---



\## Repository Structure



```text

GCORec/

│

├── data/

├── figures/

├── preprocessing/

├── train\\\_test\\\_split/

├── validation/

├── model/

└── results/

```



\---



\## Datasets



This work was evaluated on the following public datasets:



\- MovieLens 100K

\- Yelp



Dataset download links are provided in the `data` directory.



\---



\## Installation



```bash

git clone https://github.com/hvaghari/GCORec.git

cd GCORec



pip install -r requirements.txt

```



\---



\## Project Pipeline



```

Raw Dataset

\&#x20;     │

\&#x20;     ▼

Preprocessing

\&#x20;     │

\&#x20;     ▼

Train/Test Split

\&#x20;     │

\&#x20;     ▼

Validation Split

\&#x20;     │

\&#x20;     ▼

Model Training

\&#x20;     │

\&#x20;     ▼

Model Evaluation

```



\---



\## Experimental Results



The proposed GCORec model was evaluated using Recall@K and NDCG@K on the MovieLens 100K and Yelp datasets.



Detailed experimental results are reported in the paper.



\---



\## Citation



If you use this repository, please cite:



```bibtex

@article{Vaghari2025GCORec,

\&#x20; title={Group Attention for Collaborative Filtering with Sequential Feedback and Context-Aware Attributes},

\&#x20; journal={Scientific Reports},

\&#x20; year={2025}

}

```



\---



\## License



This project is released under the MIT License.

