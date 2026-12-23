import { useMutation } from "@tanstack/react-query"
import { createPlaylist } from "../api/playlists"

export default function useCreatePlaylist() {
  return useMutation({
    mutationFn: (feeds: string[]) => createPlaylist(feeds),
  })
}
