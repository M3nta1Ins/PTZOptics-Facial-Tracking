# Third-party licenses and notices

The Windows app bundles Python and third-party libraries. Each component keeps its own license; these notices do not select a license for this project's source.

The full text collected from the exact pinned runtime packages is in [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt). It also includes Python and Tcl/Tk notices used by the standalone app. It was prepared from the packages pinned in `requirements-windows-py312.lock`; update and review it whenever those dependencies or the build environment change.

The inventory covers all pinned runtime package versions, including MediaPipe, NumPy, OpenCV, ONVIF/ZeeP, and transitive dependencies. The OpenCV wheel's additional third-party notices (including FFmpeg) are included in the full license file. The FlatBuffers and SentencePiece wheels declared Apache-2.0 but did not include standalone license files; the standard Apache-2.0 terms are included in the collected text, with links to their [FlatBuffers license](https://github.com/google/flatbuffers/blob/master/LICENSE) and [SentencePiece project](https://github.com/google/sentencepiece).

The project owner has not selected a license for the project's own source. Do not assume the third-party licenses apply to this project code or that public repository access grants permission to reuse it.

