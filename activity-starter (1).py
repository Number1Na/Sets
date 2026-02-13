TODO #1: View My Playlist
# ============================================
# This function displays the user's current playlist.
# Use the display_songs() helper function.

def view_my_playlist():
    """Display the user's current playlist."""
    # TODO: Call display_songs() with my_playlist and an appropriate title
    # HINT: display_songs(my_playlist, "My Playlist")

    # YOUR CODE HERE:
    display_songs(my_playlist, "My Playlist")
    # TODO: Also display the number of songs using len()
    # HINT: print(f"Total: {len(my_playlist)} songs")

    # YOUR CODE HERE:
    print(f"Total: {len(my_playlist)}")


# ============================================
# TODO #2: Add Songs to Playlist
# ============================================
# This function lets users add songs to their playlist.
# Remember: sets automatically handle duplicates!

def add_songs():
    """Add songs to the user's playlist."""
    print("\n📀 Add Songs to Your Playlist")
    print("-" * 30)

    # Show available songs
    available = ALL_SONGS - my_playlist  # Songs not in playlist yet

    if not available:
        print("You already have all available songs!")
        return

    display_songs(available, "Available Songs")

    print("\nEnter song names (one per line, empty line to finish):")

    while True:
        song = input("  Song: ").strip()
        if not song:
            break

        # TODO: Check if the song is in ALL_SONGS (valid song)
        # If valid, add it to my_playlist using .add()
        # If not valid, print an error message
        #
        # HINT: Use 'in' to check membership
        # HINT: Use my_playlist.add(song) to add

        # YOUR CODE HERE:
        if song in ALL_SONGS:
            my_playlist.add(song)
        else:
            print("Song does not exist!")


    print(f"\nYour playlist now has {len(my_playlist)} songs.")


# ============================================
# TODO #3: Remove Songs from Playlist
# ============================================
# This function lets users remove songs from their playlist.
# Use discard() for safe removal (no error if song not found).

def remove_songs():
    """Remove songs from the user's playlist."""
    print("\n🗑️ Remove Songs from Your Playlist")
    print("-" * 30)

    if not my_playlist:
        print("Your playlist is empty!")
        return

    display_songs(my_playlist, "Your Current Playlist")

    print("\nEnter songs to remove (one per line, empty line to finish):")

    while True:
        song = input("  Remove: ").strip()
        if not song:
            break

        # TODO: Check if the song is in my_playlist
        # If yes, remove it using .discard() and confirm
        # If no, print a message that it's not in the playlist
        #
        # HINT: Check with 'if song in my_playlist'
        # HINT: Use my_playlist.discard(song) for safe removal

        # YOUR CODE HERE:
        if song in my_playlist:
            my_playlist.discard(song)
        else: print("Song does not exist!")
        pass

    print(f"\nYour playlist now has {len(my_playlist)} songs.")


# ============================================
# TODO #4: Find Common Songs (INTERSECTION)
# ============================================
# Use set intersection to find songs that appear
# in BOTH your playlist AND a friend's playlist.

def find_common_songs():
    """Find songs in common with a friend."""
    print("\n🤝 Find Songs in Common")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    # Show available friends
    print("Available friends:", ", ".join(friends_playlists.keys()))
    friend = input("Enter friend's name: ").strip()

    if friend not in friends_playlists:
        print(f"❌ {friend} not found!")
        return

    friend_songs = friends_playlists[friend]

    # TODO: Find the INTERSECTION of my_playlist and friend_songs
    # Store the result in a variable called 'common'
    #
    # HINT: Use the & operator OR .intersection() method
    # EXAMPLE: common = my_playlist & friend_songs

    # YOUR CODE HERE:
    common = friend_songs.intersection(my_playlist)
    # Display results
    if common:
        display_songs(common, f"Songs You Share with {friend}")
        # TODO: Calculate what percentage of your songs are shared
        # HINT: (len(common) / len(my_playlist)) * 100

        # YOUR CODE HERE:
        len(common) / len(my_playlist) * 100
    else:
        print(f"\n😢 You and {friend} have no songs in common!")
        print("   Maybe check out their playlist for new music?")


# ============================================
# TODO #5: Find Unique Songs (DIFFERENCE)
# ============================================
# Use set difference to find songs that are in your
# playlist but NOT in your friend's playlist.

def find_unique_songs():
    """Find songs unique to you vs a friend."""
    print("\n🎯 Find Unique Songs")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    print("Available friends:", ", ".join(friends_playlists.keys()))
    friend = input("Enter friend's name: ").strip()

    if friend not in friends_playlists:
        print(f"❌ {friend} not found!")
        return

    friend_songs = friends_playlists[friend]

    # TODO: Find songs in YOUR playlist but NOT in friend's playlist
    # Store in 'only_mine'
    #
    # HINT: Use the - operator OR .difference() method
    # EXAMPLE: only_mine = my_playlist - friend_songs

    # YOUR CODE HERE:
    only_mine = my_playlist.difference(friend_songs)
    # TODO: Find songs in FRIEND's playlist but NOT in yours
    # Store in 'only_theirs'

    # YOUR CODE HERE:
    only_theirs = set()  # Replace this!
    only_theirs = friend_songs-only_mine
    # Display results
    display_songs(only_mine, f"Songs Only You Have")
    display_songs(only_theirs, f"Songs Only {friend} Has")


# ============================================
# TODO #6: Get Recommendations (DIFFERENCE)
# ============================================
# Recommend songs from friends that the user doesn't have.

def get_recommendations():
    """Suggest songs from friends' playlists."""
    print("\n💡 Song Recommendations")
    print("-" * 30)

    # TODO: Create a set of ALL songs from ALL friends' playlists
    # Use a loop and union, or set comprehension
    #
    # HINT: Start with all_friend_songs = set()
    # HINT: Loop through friends_playlists.values() and use update()
    # OR: Use set union in a loop
    # YOUR CODE HERE:
    all_friend_songs = set()
    for playlist in friends_playlists.values():
        all_friend_songs.update(playlist)





    # TODO: Find songs your friends have that YOU don't have
    # These are your recommendations!
    #
    # HINT: Use difference: all_friend_songs - my_playlist

    # YOUR CODE HERE:
    recommendations = all_friend_songs - my_playlist

    if recommendations:
        display_songs(recommendations, "Recommended for You")
        print("\n   These songs are popular with your friends!")
    else:
        print("\n🎉 You already have all the songs your friends have!")


# ============================================
# TODO #7: Combine Playlists (UNION)
# ============================================
# Create a merged playlist with songs from both users.

def combine_playlists():
    """Combine your playlist with a friend's."""
    print("\n🔀 Combine Playlists")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    print("Available friends:", ", ".join(friends_playlists.keys()))
    friend = input("Enter friend's name: ").strip()

    if friend not in friends_playlists:
        print(f"❌ {friend} not found!")
        return

    friend_songs = friends_playlists[friend]

    # TODO: Create a UNION of both playlists
    # Store in 'combined'
    #
    # HINT: Use the | operator OR .union() method
    # EXAMPLE: combined = my_playlist | friend_songs

    # YOUR CODE HERE:
    combined = my_playlist | friend_songs

    # Display stats
    print(f"\n📊 Playlist Stats:")
    print(f"   Your songs: {len(my_playlist)}")
    print(f"   {friend}'s songs: {len(friend_songs)}")
    print(f"   Combined (no duplicates): {len(combined)}")
    print(f"   Duplicates removed: {len(my_playlist) + len(friend_songs) - len(combined)}")

    display_songs(combined, f"Combined Playlist with {friend}")


# ============================================
# TODO #8: Mark Favorites
# ============================================
# Let users mark certain songs as favorites.
# Favorites must be songs in their playlist.

def mark_favorites():
    """Mark songs as favorites."""
    global favorites

    print("\n⭐ Mark Favorites")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    display_songs(my_playlist, "Your Playlist")
    display_songs(favorites, "Current Favorites")

    print("\nEnter songs to add to favorites (empty line to finish):")

    while True:
        song = input("  Favorite: ").strip()
        if not song:
            break

        # TODO: Check if the song is in my_playlist
        # If yes, add it to favorites set
        # If no, tell the user the song must be in their playlist
        #
        # HINT: First check 'if song in my_playlist'
        # HINT: Then use favorites.add(song)

        # YOUR CODE HERE:
        if song in my_playlist:
             favorites.add(song)
        else: print("Song must be in your playlist!")
        pass

    display_songs(favorites, "Your Favorites")


# ============================================
# TODO #9: View Listening Stats
# ============================================
# Display various statistics about the user's music.

def view_stats():
    """Display listening statistics."""
    print("\n📊 Your Listening Stats")
    print("-" * 30)

    # Basic stats
    print(f"📀 Total songs in playlist: {len(my_playlist)}")
    print(f"⭐ Favorite songs: {len(favorites)}")

    # TODO: Check if favorites is a subset of my_playlist
    # It should be! (Can't have favorites that aren't in playlist)
    #
    # HINT: Use .issubset() or <= operator
    # EXAMPLE: favorites <= my_playlist

    # YOUR CODE HERE:S
    favorites.issubset(my_playlist)
    # TODO: Calculate percentage of playlist that are favorites
    # Handle the case where playlist is empty!
    # YOUR CODE HERE:

    # Compare with friends
    print(f"\n👥 Compared to Friends:")
    for friend, songs in friends_playlists.items():
        # TODO: Calculate how many songs you share with each friend
        # Use intersection

        # YOUR CODE HERE:
        print(f"   {friend}: {len(common)} songs in common")


# ============================================
# TODO #10: Check Playlist Relationships
# ============================================
# Check subset/superset relationships between playlists.

def check_relationships():
    """Check playlist subset/superset relationships."""
    print("\n🔍 Playlist Relationships")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    print("Available friends:", ", ".join(friends_playlists.keys()))
    friend = input("Enter friend's name: ").strip()

    if friend not in friends_playlists:
        print(f"❌ {friend} not found!")
        return

    friend_songs = friends_playlists[friend]

    print(f"\n📊 Comparing with {friend}:")
    print(f"   Your songs: {len(my_playlist)}")
    print(f"   {friend}'s songs: {len(friend_songs)}")

    # TODO: Check various relationships
    # 1. Is my_playlist a subset of friend_songs?
    my_playlist.issubset(friend_songs)
    # 2. Is my_playlist a superset of friend_songs?
    my_playlist.issuperset(friend_songs)
    # 3. Are they disjoint (no common songs)?
    my_playlist.isdisjoint(friend_songs)
    # 4. Are they equal?
    # HINT: Use .issubset(), .issuperset(), .isdisjoint()
    # HINT: Use == for equality
    # HINT: Use < for proper subset, > for proper superset

    # YOUR CODE HERE:
    my_playlist.isdisjoint(friend_songs)
    my_playlist.issuperset(friend_songs)
    my_playlist.issubset(friend_songs)