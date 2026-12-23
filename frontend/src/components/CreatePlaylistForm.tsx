import { Button, Flex, Paper, TagsInput, Text } from "@mantine/core"
import { useState } from "react"
import useCreatePlaylist from "../hooks/useCreatePlaylist"

export default function CreatePlaylistForm() {
  const [feeds, setFeeds] = useState<string[]>([])

  const { mutate, isPending, isError } = useCreatePlaylist()

  return (
    <Flex pt={20} gap="lg" justify="center" align="center" direction="column">
      <Paper shadow="xs" p="xl" w={1000}>
        <Text>Enter your RSS feeds here:</Text>
        <TagsInput
          loading={isPending}
          // TODO: Temporary style to display the tags vertically, this whole component
          // should be updated, probably to a custom Combobox
          styles={{
            pillsList: { flexDirection: "column" },
          }}
          value={feeds}
          onChange={setFeeds}
          error={isError}
        />
        <Flex justify={"right"} pt={20}>
          <Button
            loading={isPending}
            disabled={feeds.length === 0}
            onClick={() => mutate(feeds)}
          >
            Submit
          </Button>
        </Flex>
      </Paper>
    </Flex>
  )
}
