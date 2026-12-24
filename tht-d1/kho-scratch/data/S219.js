makeLesson("S219", {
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
        "A",
        2
      ],
      [
        "set",
        "B",
        5
      ],
      [
        "set",
        "C",
        3
      ],
      [
        "set",
        "D",
        4
      ],
      [
        "go",
        -20,
        10
      ],
      [
        "say",
        "Chọn thẻ"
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
            "So"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "So"
      ],
      [
        "set",
        "Trái",
        [
          "+",
          [
            "var",
            "A"
          ],
          [
            "var",
            "B"
          ]
        ]
      ],
      [
        "set",
        "Phải",
        [
          "+",
          [
            "var",
            "C"
          ],
          [
            "var",
            "D"
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Trái"
          ],
          [
            "var",
            "Phải"
          ]
        ],
        [
          [
            "send",
            "Cân"
          ],
          [
            "say",
            "Cân"
          ]
        ],
        [
          [
            "say",
            "Lệch"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Cân"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "A",
    "B",
    "C",
    "D",
    "Trái",
    "Phải"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        4
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "B",
        6
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "A": 2,
    "B": 5,
    "C": 3,
    "D": 4,
    "Trái": 7,
    "Phải": 7,
    "say": "Cân",
    "x": -20,
    "startX": -20
  },
  "hint": "Thêm một chấm:Đổi chấm B từ 5 thành 6.",
  "positions": [
    [
      -20,
      10
    ],
    [
      90,
      20
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36
  ],
  "layers": [
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Thẻ số. Cộng chấm trên từng thẻ rồi so hai tổng. Hai tổng bằng nhau thì cân.",
    "call": "Cân ngang khi hai tổng bằng nhau",
    "alt": 4
  }
});
