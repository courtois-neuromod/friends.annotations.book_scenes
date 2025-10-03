import pandas as pd

def _get_path_season(output_data, season):
    """Setup work path."""
    path_season = output_data / f"s{season}
    path_season.mkdir(exist_ok=True)
    return path_season

def _read_episode_seg(path_annotation, label_episode):
    # Read scene annotations
    path_episode = path_annotation / f"s{season[-1]}"
    file_episode = path_episode / f"friends_{label_episode}_manualseg.tsv"
    df = pd.read_csv(file_episode, sep="\t")

def _generate_scene_caption(path_annotation, template_scene, label_episode)
    with open(template_scene, "r") as f:
        scene_ = f.read()
def build_halfepisode(path_annotation, output_data, template_scene, season, episode, half):
    label_scene = f"s{season}e{episode}{half}"
    path_season = _get_path_season(output_data, season)

    file_halfepisode = path_season / (label + ".md")
    with file.open(file_halfepisode, "w") as f:
        scene_desc = _generate_scene_caption(source_scene, template_scene, season, episode, half)
        f.append(scene_desc)
        f.close()
