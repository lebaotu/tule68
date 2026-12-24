makeLesson("S112", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "go",
        -50,
        30
      ],
      [
        "say",
        "Gõ trống"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Chào"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Chào"
      ],
      [
        "note",
        48,
        0.5
      ],
      [
        "note",
        72,
        0.25
      ],
      [
        "dy",
        -28
      ],
      [
        "say",
        "Cúi đầu"
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Khóa"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        4
      ],
      "kind": "variable",
      "wrong": [
        "dy",
        12
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "notes": 2,
    "say": "Cúi đầu",
    "x": -50,
    "y": 2,
    "startX": -50
  },
  "hint": "Quên cúi:Đổi độ cúi từ trừ 28 thành cộng 12.",
  "positions": [
    [
      -50,
      30
    ],
    [
      80,
      40
    ],
    [
      0,
      -36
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
    "guide": "Bấm Bạn nhỏ. Tiếng mạnh là nốt trầm, tiếng nhẹ là nốt cao. Bạn cúi đầu sau tiếng nhẹ.",
    "call": "Bạn cúi đầu ở tiếng nhẹ",
    "alt": 4
  },
  "music": true
});
