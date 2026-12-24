makeLesson("S212", {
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
        "Bạn",
        4
      ],
      [
        "say",
        "Chọn bạn"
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
            "Chia"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Chia"
      ],
      [
        "set",
        "Phần",
        [
          "/",
          12,
          [
            "var",
            "Bạn"
          ]
        ]
      ],
      [
        "say",
        [
          "join",
          "Phần ",
          [
            "var",
            "Phần"
          ]
        ]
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
    "Khóa",
    "Bạn",
    "Phần"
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
        "Bạn",
        6
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Bạn": 4,
    "Phần": 3,
    "say": "Phần 3",
    "x": -40,
    "startX": -40
  },
  "hint": "Thêm hai bạn:Đổi số bạn từ 4 thành 6.",
  "positions": [
    [
      -40,
      0
    ],
    [
      70,
      10
    ],
    [
      0,
      -30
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
    "guide": "Bấm Bạn nhỏ. Chia 12 phần bánh cho số bạn đã chọn. Mỗi bạn nhận một phần bằng nhau.",
    "call": "Hiện phần mỗi bạn được ăn",
    "alt": 4
  }
});
