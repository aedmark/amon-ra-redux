;;; Sierra Script 1.0 - (do not remove this comment)
;;; Decompiled by sluicebox
(script# 775)
(include sci.sh)
(use Main)
(use eRS)
(use Inset)
(use Talker)
(use PolyPath)
(use Polygon)
(use LoadMany)
(use Actor)
(use System)

(public
	rm775 0
	Steve 12
)

(local
	local0
	local1 = 100
)

(instance rm775 of LBRoom
	(properties
		name {rm775}
		picture 120
		style 10
	)

	(method (init)
		(LoadMany rsVIEW 123 121 1125 125)
		(LoadMany rsSOUND 121 120)
		(gEgo init: normalize: setScale: 167 posn: 240 160)
		(super init:)
		(gTheIconBar disable:)
		(gGame setCursor: 996)
		(self
			addObstacle:
				((Polygon new:)
					type: 3
					init:
						84
						154
						83
						176
						183
						176
						241
						168
						241
						149
						199
						149
						126
						149
						91
						154
					yourself:
				)
		)
		(gGameMusic1 number: 332 flags: 1 loop: -1 play:)
		(steve init: setScale: 158)
		(gCurRoom setScript: sTalkSteve)
	)
)

(instance sTalkSteve of Script
	(properties
		name {sTalkSteve}
	)

	(method (doit)
		(if (and local0 local1)
			(Palette palSET_INTENSITY 0 255 (-- local1))
			(if (not local1)
				(self cue:)
			)
		)
		(super doit:)
	)

	(method (changeState param1)
		(switch (= state param1)
			(0
				(gGame handsOff:)
				(gEgo setMotion: PolyPath 197 155 self)
				((ScriptID 1881 2) ; Laura
					x: 203
					y: 17
					textX: -180
					textY: 0
				)
			)
			(1
				(Face gEgo steve self)
			)
			(2
				(togetherView init: setPri: 14)
				(= cycles 4)
			)
			(3
				(gMessager say: 1 0 0 0 self)
			)
			(4
				(gCurRoom setInset: inDagger)
				(= seconds 4)
			)
			(5
				(inDagger dispose:)
				(= cycles 2)
			)
			(6
				(gMessager say: 1 0 1 0 self)
			)
			(7
				(if (IsFlag 126)
					(gMessager say: 1 0 3 0 self)
				else
					(= cycles 1)
				)
			)
			(8
				(gMessager say: 1 0 2 0 self)
				(gGameMusic1 number: 334 flags: 1 loop: 1 play: self)
			)
			(9
				(= local0 1)
			)
			(10 0)
			(11
				(togetherView hide:)
				(= cycles 4)
				(gCurRoom newRoom: 785)
				(self dispose:)
			)
		)
	)
)

(instance steve of Actor
	(properties
		name {steve}
		x 184
		y 145
		view 121
		loop 5
	)
)

(instance Steve of Talker
	(properties
		name {Steve}
		x 78
		y 100
		view 1125
		loop 3
		disposeWhenDone 0
		talkWidth 110
		back 15
		textX 81
		textY -90
	)

	(method (init)
		(= font gUserFont)
		(super init: tSteveBust tSteveEyes tSteveMouth &rest)
	)
)

(instance tSteveMouth of Prop
	(properties
		name {tSteveMouth}
		nsTop 14
		nsLeft 4
		view 1125
	)
)

(instance tSteveEyes of Prop
	(properties
		name {tSteveEyes}
		nsTop 9
		nsLeft 6
		view 1125
		loop 2
	)
)

(instance tSteveBust of View
	(properties
		name {tSteveBust}
		view 1125
		loop 1
	)
)

(instance togetherView of View
	(properties
		name {togetherView}
		x 25
		y 80
		view 125
	)
)

(instance inDagger of Inset
	(properties
		name {inDagger}
		view 123
		x 95
		y 57
		hideTheCast 1
	)
)
