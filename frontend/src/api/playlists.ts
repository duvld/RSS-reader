import { API_URL } from "../config/env"

interface CreatePlaylistResponse {
  id: string
}

export function createPlaylist(feeds: string[]): Promise<CreatePlaylistResponse> {
  return fetch(`${API_URL}/api/playlists/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ feeds }),
  }).then((response) => {
    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`)
    }

    return response.json() as Promise<CreatePlaylistResponse>
  })
}
