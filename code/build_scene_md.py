from string import Template
from pathlib import Path
import pandas as pd

def _get_path_season(output_data, season):
    """Setup work path."""
    path_season = output_data / f"s{season}"
    path_season.mkdir(exist_ok=True, parents=True)
    return path_season

def _read_template_seg(file_template):
    """Read the template of description for one segment."""
    with open(file_template, "r") as f:
        template_seg = f.read()
    return Template(template_seg)

def _read_episode_seg(path_annotation, label_episode):
    # Read scene annotations
    path_episode = path_annotation / f"s{season[-1]}"
    file_episode = path_episode / f"friends_{label_episode}_manualseg.tsv"
    return pd.read_csv(file_episode, sep="\t")

def _generate_seg_caption(template_seg, df):
    """Populate scene template."""
    # Define values to substitute
    data = {
        "label_episode": df["episode"],
        "scene": df["scene"],
        "segment": df["segment"],
        "caption_fr": df["caption_fr"],
        "caption_en": df["caption_en"],
    }
    return template_seg.substitute(data)

def build_halfepisode(path_annotation, output_data, file_template, season, episode, half):
    label_episode = f"s{season}e{episode}{half}"
    path_season = _get_path_season(output_data, season)

    template_seg = _read_template_seg(file_template)
    df = _read_episode_seg(path_annotation, label_episode)
    md_segments = []
    for _, row in df.iterrows():
        md_segments.append(_generate_seg_caption(template_seg, row))
    md_episode = "\n\n".join(md_segments)
    return md_episode
