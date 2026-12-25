import { API_URL } from "../config/env"

interface CreatePlaylistResponse {
  id: string
}

interface ApiError {
  message: string
}

export function createPlaylist(feeds: string[]): Promise<CreatePlaylistResponse> {
  return fetch(`${API_URL}/api/playlists/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ feeds }),
  }).then((response) => {
    if (!response.ok) {
      return response.json().then((error: ApiError) => {
        throw new Error(error.message)
      })
    }

    return response.json() as Promise<CreatePlaylistResponse>
  })
}
