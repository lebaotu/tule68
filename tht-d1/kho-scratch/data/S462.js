makeLesson("S462", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Bước",
        4
      ],
      [
        "set",
        "Dài",
        30
      ],
      [
        "say",
        "Bấm bước"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "set",
        "Quãng",
        [
          "×",
          [
            "var",
            "Bước"
          ],
          [
            "var",
            "Dài"
          ]
        ]
      ],
      [
        "set",
        "Vượt",
        [
          "-",
          [
            "var",
            "Quãng"
          ],
          100
        ]
      ],
      [
        "say",
        [
          "join",
          "Vượt ",
          [
            "var",
            "Vượt"
          ]
        ]
      ],
      [
        "send",
        "Tới"
      ]
    ],
    [
      1,
      [
        "receive",
        "Tới"
      ],
      [
        "wear",
        "Hai"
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
    "Bước",
    "Dài",
    "Quãng",
    "Vượt"
  ],
  "lists": {},
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Dài",
        40
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Bước": 4,
    "Dài": 30,
    "Quãng": 120,
    "Vượt": 20,
    "say": "Vượt 20",
    "x": -40,
    "startX": -40
  },
  "hint": "Dài thêm một bước:Đổi mỗi bước từ 30 thành 40.",
  "positions": [
    [
      -40,
      0
    ],
    [
      80,
      16
    ],
    [
      20,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    40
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
    "guide": "Bấm Thỏ. Bốn bước, mỗi bước dài 30. Vạch ở mốc 100. Đọc đoạn vượt quá.",
    "call": "Báo số bước và đoạn vượt quá",
    "alt": 4
  }
});
