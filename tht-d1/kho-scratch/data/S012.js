makeLesson("S012", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "go",
        -80,
        40
      ],
      [
        "say",
        "Kéo cánh"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "send",
        "Khép"
      ]
    ],
    [
      0,
      [
        "receive",
        "Khép"
      ],
      [
        "go",
        -18,
        20
      ],
      [
        "say",
        "Khép"
      ]
    ],
    [
      1,
      [
        "flag"
      ],
      [
        "go",
        80,
        -30
      ]
    ],
    [
      1,
      [
        "receive",
        "Khép"
      ],
      [
        "go",
        18,
        20
      ]
    ]
  ],
  "vars": [],
  "lists": {},
  "hiddenVars": [],
  "bugs": [
    {
      "path": [
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "go",
        -18,
        -20
      ]
    }
  ],
  "count": 1,
  "tests": {
    "say": "Khép",
    "x": -18,
    "y": 20,
    "startX": -80,
    "other": 18,
    "otherY": 20
  },
  "hint": "Lệch độ cao:Đổi độ cao cánh trái từ 20 thành âm 20.",
  "positions": [
    [
      -80,
      40
    ],
    [
      80,
      -30
    ],
    [
      0,
      20
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    70
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Chim sẻ. Kéo cánh trái vào gần trục. Bướm sang phía đối diện và giữ đúng độ cao của cánh trái.",
    "call": "Hai cánh khép tại trục giữa",
    "alt": 4
  }
});
