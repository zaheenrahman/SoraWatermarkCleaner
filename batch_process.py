from pathlib import Path
from sorawm.core import SoraWM
from tqdm import tqdm

def batch_process_videos(
    input_folder: str | Path,
    output_folder: str | Path,
    preserve_structure: bool = True
):
    """
    Process multiple videos and save to output folder.
    
    Args:
        input_folder: Folder containing videos to process
        output_folder: Folder to save cleaned videos
        preserve_structure: If True, preserves subfolder structure. If False, flattens to single folder.
    """
    input_path = Path(input_folder)
    output_path = Path(output_folder)
    
    # Find all video files
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv']
    video_files = []
    for ext in video_extensions:
        video_files.extend(input_path.rglob(f'*{ext}'))
        video_files.extend(input_path.rglob(f'*{ext.upper()}'))
    
    if not video_files:
        print(f"No video files found in {input_folder}")
        return
    
    print(f"Found {len(video_files)} video(s) to process")
    
    # Initialize SoraWM once
    sora_wm = SoraWM()
    
    for video_file in video_files:
        print(f"\n{'='*60}")
        print(f"Processing: {video_file.name}")
        print(f"{'='*60}")
        
        try:
            # Determine output path
            if preserve_structure:
                # Keep subfolder structure
                relative_path = video_file.relative_to(input_path)
                output_file = output_path / relative_path.parent / f"cleaned_{video_file.name}"
            else:
                # Flatten to single output folder
                output_file = output_path / f"cleaned_{video_file.name}"
            
            # Create output directory
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            # Process video
            sora_wm.run(video_file, output_file)
            print(f"✓ Saved: {output_file}")
            
        except Exception as e:
            print(f"✗ Error processing {video_file.name}: {e}")
            continue
    
    print(f"\n{'='*60}")
    print(f"Batch processing complete!")
    print(f"Output folder: {output_path}")
    print(f"{'='*60}")


if __name__ == "__main__":
    # Example 1: Process all videos in 'input_videos' folder, preserve structure
    input_folder = "input_videos"
    output_folder = "output_videos"
    
    batch_process_videos(
        input_folder=input_folder,
        output_folder=output_folder,
        preserve_structure=True  # Set to False to flatten all videos to single folder
    )


