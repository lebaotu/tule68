makeLesson("S124", {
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
        "set",
        "Phách",
        0
      ],
      [
        "set",
        "Nhẹ",
        0
      ],
      [
        "go",
        -90,
        -10
      ],
      [
        "say",
        "Chọn nhịp"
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
            "tempo",
            120
          ],
          [
            "send",
            "Nhịp"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Nhịp"
      ],
      [
        "repeat",
        2,
        [
          [
            "add",
            "Phách",
            1
          ],
          [
            "note",
            60,
            0.25
          ],
          [
            "dx",
            30
          ],
          [
            "send",
            "Nhẹ"
          ]
        ]
      ],
      [
        "go",
        -90,
        -10
      ],
      [
        "send",
        "Khép"
      ],
      [
        "say",
        "Khép chân"
      ]
    ],
    [
      1,
      [
        "flag"
      ],
      [
        "go",
        70,
        -10
      ]
    ],
    [
      1,
      [
        "receive",
        "Nhẹ"
      ],
      [
        "note",
        67,
        0.25
      ],
      [
        "dx",
        24
      ],
      [
        "add",
        "Nhẹ",
        1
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
        70,
        -10
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "wear",
        "Một"
      ],
      [
        "go",
        0,
        40
      ]
    ],
    [
      2,
      [
        "receive",
        "Nhẹ"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "receive",
        "Khép"
      ],
      [
        "wear",
        "Một"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Phách",
    "Nhẹ"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "repeat",
        1,
        [
          [
            "add",
            "Phách",
            1
          ],
          [
            "note",
            60,
            0.25
          ],
          [
            "dx",
            30
          ],
          [
            "send",
            "Nhẹ"
          ]
        ]
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": -90,
    "startX": -90,
    "other": 70,
    "Phách": 2,
    "Nhẹ": 2,
    "notes": 4,
    "say": "Khép chân",
    "tempo": 120
  },
  "hint": "Bớt một phách:Đổi số lần lặp từ 2 thành 1.",
  "positions": [
    [
      -90,
      -10
    ],
    [
      70,
      -10
    ],
    [
      0,
      40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    80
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
    "guide": "Bấm Bạn nhỏ. Phách mạnh thì chân trái bước với nốt trầm. Phách nhẹ thì chân phải bước với nốt cao. Hết ô nhịp, hai bạn khép chân.",
    "call": "Hai bạn khép chân cuối ô nhịp",
    "alt": 4
  },
  "music": true
});
