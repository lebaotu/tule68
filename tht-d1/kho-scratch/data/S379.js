makeLesson("S379", {
  "scripts": [
    [
      1,
      [
        "flag"
      ],
      [
        "go",
        40,
        -80
      ]
    ],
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
        "Giỏ",
        0
      ],
      [
        "set",
        "Nước",
        0
      ],
      [
        "set",
        "Vạch",
        2
      ],
      [
        "say",
        "Hứng ngọc"
      ]
    ],
    [
      2,
      [
        "click"
      ],
      [
        "add",
        "Giỏ",
        1
      ]
    ],
    [
      1,
      [
        "click"
      ],
      [
        "add",
        "Nước",
        1
      ],
      [
        "go",
        40,
        [
          "+",
          -80,
          [
            "×",
            [
              "var",
              "Nước"
            ],
            40
          ]
        ]
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Giỏ"
          ],
          0
        ],
        [
          [
            "say",
            "Chưa hứng"
          ]
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "either",
            [
              "<",
              [
                "var",
                "Giỏ"
              ],
              3
            ],
            [
              [
                "say",
                "Thiếu"
              ]
            ],
            [
              [
                "either",
                [
                  "<",
                  [
                    "var",
                    "Nước"
                  ],
                  [
                    "var",
                    "Vạch"
                  ]
                ],
                [
                  [
                    "say",
                    "Qua màn"
                  ]
                ],
                [
                  [
                    "say",
                    "Ngập"
                  ]
                ]
              ]
            ]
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
    "Giỏ",
    "Nước",
    "Vạch"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        1,
        5
      ],
      "kind": "condition",
      "wrong": [
        "set",
        "Vạch",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Giỏ": 3,
    "Nước": 1,
    "Vạch": 2,
    "Khóa": 1,
    "say": "Qua màn",
    "x": -30,
    "y": 20,
    "startX": -30,
    "otherY": -40
  },
  "hint": "Vạch ngập sớm:Đổi vạch ngập từ 2 thành 1.",
  "positions": [
    [
      -30,
      20
    ],
    [
      40,
      -80
    ],
    [
      110,
      40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    50,
    36
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "gesture",
    "target": 0,
    "taps": 1,
    "guide": "Bấm Ngọc để hứng, bấm Giọt nước nếu bỏ lỡ. Ba ngọc và một giọt thì qua màn. Hai ngọc thì thiếu. Bấm Giỏ sao khi chưa hứng thì được nhắc. Nước tới vạch thì ngập.",
    "call": "Qua màn khi giỏ đủ trước lúc ngập",
    "alt": 4,
    "gestures": [
      {
        "kind": "clicks",
        "steps": [
          {
            "actor": 2
          },
          {
            "actor": 2
          },
          {
            "actor": 2
          },
          {
            "actor": 1
          },
          {
            "actor": 0
          }
        ],
        "expect": {
          "Giỏ": 3,
          "Nước": 1,
          "Vạch": 2,
          "Khóa": 1,
          "say": "Qua màn",
          "x": -30,
          "y": 20,
          "startX": -30,
          "otherY": -40
        }
      },
      {
        "kind": "clicks",
        "steps": [
          {
            "actor": 2
          },
          {
            "actor": 2
          },
          {
            "actor": 0
          }
        ],
        "expect": {
          "Giỏ": 2,
          "Nước": 0,
          "Vạch": 2,
          "Khóa": 1,
          "say": "Thiếu",
          "x": -30,
          "y": 20,
          "startX": -30,
          "otherY": -80
        }
      },
      {
        "kind": "clicks",
        "steps": [
          {
            "actor": 0
          }
        ],
        "expect": {
          "Giỏ": 0,
          "Nước": 0,
          "Vạch": 2,
          "Khóa": 0,
          "say": "Chưa hứng",
          "x": -30,
          "y": 20,
          "startX": -30,
          "otherY": -80
        }
      }
    ]
  }
});
