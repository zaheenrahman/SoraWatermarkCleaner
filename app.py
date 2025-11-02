import shutil
import tempfile
from pathlib import Path

import streamlit as st

from sorawm.core import SoraWM


def main():
    st.set_page_config(
        page_title="Sora Watermark Cleaner", page_icon="🎬", layout="centered"
    )

    st.title("🎬 Sora Watermark Cleaner")
    st.markdown("Remove watermarks from Sora-generated videos with ease")

    # Initialize SoraWM
    if "sora_wm" not in st.session_state:
        with st.spinner("Loading AI models..."):
            st.session_state.sora_wm = SoraWM()

    st.markdown("---")

    # File uploader - now accepts multiple files
    uploaded_files = st.file_uploader(
        "Upload your videos",
        type=["mp4", "avi", "mov", "mkv"],
        help="Select one or more video files to remove watermarks",
        accept_multiple_files=True,
    )

    if uploaded_files:
        # Display uploaded files info
        st.success(f"✅ Uploaded {len(uploaded_files)} video(s)")
        
        # Show file list
        with st.expander("📁 Uploaded Files", expanded=True):
            for idx, file in enumerate(uploaded_files, 1):
                st.write(f"{idx}. {file.name}")

        # Process button
        if st.button("🚀 Remove Watermarks", type="primary", use_container_width=True):
            with tempfile.TemporaryDirectory() as tmp_dir:
                tmp_path = Path(tmp_dir)
                output_dir = tmp_path / "cleaned"
                output_dir.mkdir(exist_ok=True)
                
                processed_files = []
                
                # Overall progress
                overall_progress = st.progress(0)
                overall_status = st.empty()
                
                for file_idx, uploaded_file in enumerate(uploaded_files):
                    overall_status.text(f"Processing {file_idx + 1}/{len(uploaded_files)}: {uploaded_file.name}")
                    
                    # Save uploaded file
                    input_path = tmp_path / uploaded_file.name
                    with open(input_path, "wb") as f:
                        f.write(uploaded_file.read())

                    # Process video
                    output_path = output_dir / f"cleaned_{uploaded_file.name}"

                    try:
                        # Create progress bar and status text for current video
                        video_progress_bar = st.progress(0)
                        video_status_text = st.empty()

                        def update_progress(progress: int):
                            video_progress_bar.progress(progress / 100)
                            if progress < 50:
                                video_status_text.text(f"🔍 Detecting watermarks... {progress}%")
                            elif progress < 95:
                                video_status_text.text(f"🧹 Removing watermarks... {progress}%")
                            else:
                                video_status_text.text(f"🎵 Merging audio... {progress}%")

                        # Run the watermark removal with progress callback
                        st.session_state.sora_wm.run(
                            input_path, output_path, progress_callback=update_progress
                        )

                        # Complete the video progress bar
                        video_progress_bar.progress(100)
                        video_status_text.text(f"✅ {uploaded_file.name} complete!")
                        
                        processed_files.append((uploaded_file.name, output_path))

                    except Exception as e:
                        st.error(f"❌ Error processing {uploaded_file.name}: {str(e)}")
                        continue
                    
                    # Update overall progress
                    overall_progress.progress((file_idx + 1) / len(uploaded_files))
                
                overall_status.text(f"✅ All videos processed! ({len(processed_files)}/{len(uploaded_files)} successful)")
                
                if processed_files:
                    st.success(f"✅ Successfully processed {len(processed_files)} video(s)!")

                    # Display results
                    st.markdown("### Results")
                    
                    for original_name, output_path in processed_files:
                        with st.expander(f"📹 {original_name}", expanded=False):
                            st.video(str(output_path))
                            
                            # Download button for individual video
                            with open(output_path, "rb") as f:
                                st.download_button(
                                    label=f"⬇️ Download {original_name}",
                                    data=f,
                                    file_name=f"cleaned_{original_name}",
                                    mime="video/mp4",
                                    use_container_width=True,
                                    key=f"download_{original_name}",
                                )
                    
                    # Create ZIP of all processed videos
                    if len(processed_files) > 1:
                        st.markdown("### Download All")
                        zip_path = tmp_path / "cleaned_videos.zip"
                        
                        import zipfile
                        with zipfile.ZipFile(zip_path, 'w') as zipf:
                            for original_name, output_path in processed_files:
                                zipf.write(output_path, f"cleaned_{original_name}")
                        
                        with open(zip_path, "rb") as f:
                            st.download_button(
                                label="📦 Download All as ZIP",
                                data=f,
                                file_name="cleaned_videos.zip",
                                mime="application/zip",
                                use_container_width=True,
                            )

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center'>
            <p>Built with ❤️ using Streamlit and AI</p>
            <p><a href='https://github.com/linkedlist771/SoraWatermarkCleaner'>GitHub Repository</a></p>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
