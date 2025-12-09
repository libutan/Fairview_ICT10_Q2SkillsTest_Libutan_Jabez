from pyscript import display, document


# clubs_info: chosen as a plain Python dict for simplicity and direct
# lookup by club name. This keeps the UI code straightforward: the
# dropdown value maps directly to a key in this dict and returns a
# small immutable-ish record (another dict) with the club's fields.
# Using a dict keyed by club name makes reads O(1) and keeps the
#   template/HTML simple (no database, no async calls required).
# Each club entry is a small dict rather than a custom class to
#   keep serialization easy and compatible with JSON if export is
#   needed later.
# Member counts are stored as integers here; these are authoritative
#   values you can update programmatically (e.g., increment on join).
#
# Keeping this explanation near the data structure helps future
# maintainers understand why it was chosen and where to change it.
#
# `clubs_info` fields:
#   description (str), meeting_time (str), location (str),
#   club_moderator (str), number_of_members (int)
clubs_info = {
	"Marching Band": {
		"description": "School marching band performing at events and competitions.",
		"meeting_time": "Tuesday & Wednesday, 03:00-04:30 PM",
		"location": "Band Room",
		"club_moderator": "Mr. Emilio Alumno",
		"number_of_members": 42
	},
	"Glee Club": {
		"description": "Vocal ensemble for choral singing and performances.",
		"meeting_time": "Monday, 03:00-05:00 PM",
		"location": "High School Music Room",
		"club_moderator": "Mr. Denver Martin",
		"number_of_members": 28
	},
	"Dance Club": {
		"description": "Dance practice and choreography for school shows.",
		"meeting_time": "Tuesday, 03:00-05:00 PM",
		"location": "Teatro Preciosa",
		"club_moderator": "Mr. Alfred Cases",
		"number_of_members": 26
	},
	"Science Club": {
		"description": "Hands-on experiments and science projects.",
		"meeting_time": "Tuesday, 03:00-04:00 PM",
		"location": "Room 404",
		"club_moderator": "Ms. Jameelyn Maramag",
		"number_of_members": 18
	},
	"Math Club": {
		"description": "Math enrichment, problem-solving, and contests.",
		"meeting_time": "Monday, 02:30-03:00 PM",
		"location": "Room 404",
		"club_moderator": "Mr. Nichol Gabuya",
		"number_of_members": 17
	},
	"Communications Arts Club": {
		"description": "Media, speech, and communications projects.",
		"meeting_time": "Wednesday & Friday, 03:00-04:00 PM",
		"location": "Room 406",
		"club_moderator": "Ms. Yannis Fernandez",
		"number_of_members": 15
	},
	"COCC": {
		"description": "Cadet Officer Candidate Course - leadership and training.",
		"meeting_time": "Wednesday, 02:30-04:30 PM",
		"location": "Quadrangle / Teatro Preciosa",
		"club_moderator": "SSgt. Jemima David PA",
		"number_of_members": 24
	},
	"Social Science Club": {
		"description": "Discussions and projects in social sciences.",
		"meeting_time": "Tuesday, 03:00-04:00 PM",
		"location": "Room 409",
		"club_moderator": "Mr. Roberto Lim",
		"number_of_members": 21
	},
	"Volleyball Varsity": {
		"description": "Varsity volleyball team practices and matches.",
		"meeting_time": "Wednesday, 03:00-04:00 PM",
		"location": "Quadrangle",
		"club_moderator": "Mr. Adrian Ruiz",
		"number_of_members": 24
	},
	"Basketball Varsity": {
		"description": "Varsity basketball team practices and matches.",
		"meeting_time": "Monday, 03:00-04:00 PM",
		"location": "Quadrangle",
		"club_moderator": "Mr. Adrian Ruiz",
		"number_of_members": 16
	}
}


def show_selected_club(e):

	# Get dropdown element and selected value (defensive checks)
	sel = document.getElementById("club")
	if not sel:
		return
	name = getattr(sel, "value", None)
	if not name:
		return

	# Lookup club info directly from the dict (fast, simple)
	info = clubs_info.get(name)
	if not info:
		display(f"No information found for {name}.", target="club_info")
		return

	# Build a short plain-text representation. We prefer plain text so
	# the output is resilient across environments (no HTML parsing
	# differences) and easier to copy/paste if needed.
	out = (
		f"{name}\n"
		f"{info['description']}\n"
		f"Meeting: {info['meeting_time']}  Location: {info['location']}\n"
		f"Moderator: {info['club_moderator']}  Members: {info['number_of_members']}\n"
	)

	# Replace previous output to avoid accumulating messages when switching selections
	try:
		tgt = document.getElementById("club_info")
		if tgt is not None:
			# Try PyScript's proxied element first (has `.element`). If that
			# fails, fall back to direct assignment on the proxy object.
			try:
				tgt.element.innerText = out
				return
			except Exception:
				try:
					tgt.innerText = out
					return
				except Exception:
					pass

		display(out, target="club_info")
	except Exception:
		print(out)

