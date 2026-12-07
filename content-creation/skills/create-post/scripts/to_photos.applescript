-- Add a finished post to an album in the Mac's Photos app, in order.
-- With iCloud Photos on, the album reaches the phone's camera roll within minutes.
--
--   osascript to_photos.applescript "TikTok · my-post" out/slides/01.png out/slides/02.png ...
--
-- Photos imports in no fixed order, so each item's date is set one second apart
-- by its position in the argument list: the slides sit together and in sequence
-- in the camera roll and in TikTok's photo picker. Running it again re-dates
-- items already in the album instead of importing duplicates.

on run argv
	if (count of argv) < 2 then error "usage: to_photos.applescript <album> <file> [file ...]"
	set albumName to item 1 of argv
	set cwd to system attribute "PWD"
	set fileList to {}
	set nameList to {}
	repeat with i from 2 to count of argv
		set p to item i of argv
		if p does not start with "/" then set p to cwd & "/" & p
		set end of fileList to (POSIX file p) as alias
		set end of nameList to do shell script "basename " & quoted form of p
	end repeat

	tell application "Photos"
		if not (exists album albumName) then make new album named albumName
		set theAlbum to album albumName
		if (count of media items of theAlbum) is 0 then
			import fileList into theAlbum skip check duplicates true
		end if
		set t to current date
		set placed to 0
		repeat with m in (get media items of theAlbum)
			set fname to filename of m
			repeat with i from 1 to count of nameList
				if item i of nameList is fname then
					set date of m to t + i
					set placed to placed + 1
					exit repeat
				end if
			end repeat
		end repeat
	end tell
	return "placed " & placed & " of " & (count of nameList) & " in Photos album \"" & albumName & "\""
end run
