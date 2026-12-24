makeLesson("S018", {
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
        "Cuối",
        0
      ],
      [
        "go",
        -30,
        0
      ],
      [
        "say",
        "Tan học"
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
            "Tỏa"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Tỏa"
      ],
      [
        "go",
        -200,
        10
      ],
      [
        "send",
        "Bạn"
      ]
    ],
    [
      1,
      [
        "receive",
        "Bạn"
      ],
      [
        "go",
        200,
        10
      ],
      [
        "set",
        "Cuối",
        1
      ],
      [
        "send",
        "Khép"
      ]
    ],
    [
      2,
      [
        "receive",
        "Khép"
      ],
      [
        "go",
        0,
        90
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
        30,
        0
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        0,
        40
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Cuối"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        3,
        4
      ],
      "kind": "variable",
      "wrong": [
        "say",
        "Còn trong"
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Cuối": 1,
    "say": "Khép",
    "x": -200,
    "y": 10,
    "startX": -30,
    "other": 200,
    "otherY": 10
  },
  "hint": "Cổng khép sớm:Đổi tín hiệu khép cổng thành lời còn trong sân.",
  "positions": [
    [
      -30,
      0
    ],
    [
      30,
      0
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
    "guide": "Bấm Bạn nhỏ. Hai bạn tỏa về hai mép. Cổng chỉ khép sau khi bạn đi sau cùng đã ra khỏi sân.",
    "call": "Cổng khép khi bạn cuối ra",
    "alt": 4
  }
});
