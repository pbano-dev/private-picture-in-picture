// Copyright 2018 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//      http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.
//
// Modified in 2026: reduced to a one-shot, user-initiated PiP toggle. This
// file performs no networking, storage, telemetry, messaging, or logging.

(() => {
  const currentVideo = document.pictureInPictureElement;

  if (currentVideo) {
    void document.exitPictureInPicture().catch(() => {});
    return;
  }

  const video = Array.from(document.querySelectorAll("video"))
    .filter((candidate) => candidate.readyState !== 0)
    .filter((candidate) => !candidate.disablePictureInPicture)
    .map((candidate) => {
      const rect = candidate.getBoundingClientRect();
      return {
        candidate,
        visibleArea: Math.max(0, rect.width) * Math.max(0, rect.height)
      };
    })
    .sort((left, right) => right.visibleArea - left.visibleArea)[0]?.candidate;

  if (!video) {
    return;
  }

  void video.requestPictureInPicture().catch(() => {});
})();
