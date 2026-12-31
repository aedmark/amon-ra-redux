;;; Sierra Script 1.0 - (do not remove this comment)
;;; Decompiled by sluicebox
(script# 21)
(include sci.sh)
(use Main)
(use System)

(public
	addCluesCode 0
	dropCluesCode 1
)

(local
	local0
	local1
)

(instance addCluesCode of Code
	(properties
		name {addCluesCode}
	)

	(method (doit param1 &tmp temp0 temp1 temp2 temp3)
		(switch (/ param1 256)
			(1
				(= local1 18)
				(= local0 @global202)
			)
			(2
				(= local1 8)
				(= local0 @global220)
			)
			(3
				(= local1 35)
				(= local0 @global228)
			)
			(4
				(= local1 32)
				(= local0 @global263)
			)
		)
		(= temp1 -1)
		(for ((= temp0 0)) (< temp0 local1) ((++ temp0))
			(= temp2 (Memory memPEEK (+ local0 (* 2 temp0))))
			(if (== (mod temp2 4096) param1)
				(return)
			)
			(if (and (== temp1 -1) (not temp2))
				(= temp1 temp0)
			)
		)
		(if (== temp1 -1)
			(return)
		)
		(if (== (/ param1 256) 4)
			(for ((= temp0 0)) (< temp0 temp1) ((++ temp0))
				(= temp2 (mod (Memory memPEEK (+ local0 (* 2 temp0))) 4096))
				(if
					(or
						(and (<= param1 1088) (> temp2 1088))
						(and (> param1 1088) (> temp2 param1))
					)
					(break)
				)
			)
			(if (< temp0 temp1)
				(for ((= temp3 (- temp1 1))) (>= temp3 temp0) ((-- temp3))
					(Memory
						memPOKE
						(+ local0 (* 2 (+ temp3 1)))
						(Memory memPEEK (+ local0 (* 2 temp3)))
					)
				)
				(Memory memPOKE (+ local0 (* 2 temp0)) param1)
				(return)
			)
		)
		(Memory memPOKE (+ local0 (* 2 temp1)) param1)
	)
)

(instance dropCluesCode of Code
	(properties
		name {dropCluesCode}
	)

	(method (doit param1 &tmp temp0 temp1)
		(switch (/ param1 256)
			(1
				(= local1 18)
				(= local0 @global202)
			)
			(2
				(= local1 8)
				(= local0 @global220)
			)
			(3
				(= local1 35)
				(= local0 @global228)
			)
			(4
				(= local1 32)
				(= local0 @global263)
			)
		)
		(= temp1 -1)
		(for ((= temp0 0)) (< temp0 local1) ((++ temp0))
			(if (== (mod (Memory memPEEK (+ local0 (* 2 temp0))) 4096) param1)
				(= temp1 temp0)
				(= temp0 local1)
			)
		)
		(if (>= temp1 0)
			(for ((= temp0 temp1)) (< temp0 local1) ((++ temp0))
				(Memory
					memPOKE
					(+ local0 (* 2 temp0))
					(Memory memPEEK (+ local0 (* 2 temp0) 2))
				)
			)
			(Memory memPOKE (+ local0 (* 2 (- local1 1))) 0)
		)
	)
)
