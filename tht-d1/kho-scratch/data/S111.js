makeLesson("S111", {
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
        "Giờ",
        8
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
            "if",
            [
              "=",
              [
                "var",
                "Giờ"
              ],
              8
            ],
            [
              [
                "send",
                "Vang"
              ]
            ]
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Vang"
      ],
      [
        "note",
        72,
        0.25
      ],
      [
        "say",
        "Một hồi"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "say",
        "Lớp chưa vào"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Giờ"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Giờ",
        7
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Giờ": 8,
    "Khóa": 1,
    "notes": 1,
    "say": "Một hồi"
  },
  "hint": "Dời kim khỏi mốc:Đổi giờ 8 thành 7 rồi bấm chuông.",
  "positions": [
    [
      -70,
      30
    ],
    [
      40,
      50
    ],
    [
      140,
      -20
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    60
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
    "guide": "Bấm Chuông khi kim đã ở giờ 8. Chuông chỉ phát một nốt nếu đúng mốc, và lần bấm sau không kêu thêm.",
    "call": "Cả lớp nghe đúng một hồi",
    "alt": 4
  },
  "music": true
});
