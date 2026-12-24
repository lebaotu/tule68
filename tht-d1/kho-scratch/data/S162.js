makeLesson("S162", {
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
        "clear"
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
            "down"
          ],
          [
            "go",
            10,
            40
          ],
          [
            "go",
            40,
            0
          ],
          [
            "go",
            -20,
            0
          ],
          [
            "say",
            "Khép cánh"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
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
        1,
        2,
        2,
        4
      ],
      "kind": "variable",
      "wrong": [
        "go",
        40,
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "x": -20,
    "y": 0,
    "startX": -20,
    "lines": 3,
    "say": "Khép cánh"
  },
  "hint": "Không khép đầu:Đổi điểm khép từ x −20 thành x 40.",
  "positions": [
    [
      -20,
      0
    ],
    [
      100,
      36
    ],
    [
      0,
      -50
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    50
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
    "guide": "Bấm Bút vẽ. Vẽ cung đi qua đỉnh rồi cung về thẳng. Hai cung chung đầu gốc và đầu cánh thì một cánh khép.",
    "call": "Khép được một cánh hoa",
    "alt": 4
  },
  "pen": true
});
