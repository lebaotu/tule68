makeLesson("S379", {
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
        "wipe",
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        0,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "say",
        "Hứng ngọc"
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
            "Hứng"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Hứng"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        4,
        [
          [
            "set",
            "Món",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Dãy"
            ]
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "Món"
              ],
              1
            ],
            [
              [
                "add",
                "Giỏ",
                1
              ]
            ],
            [
              [
                "add",
                "Nước",
                1
              ]
            ]
          ],
          [
            "add",
            "i",
            1
          ]
        ]
      ],
      [
        "send",
        "Dâng"
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Giỏ"
          ],
          3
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
                "send",
                "Qua"
              ]
            ],
            [
              [
                "say",
                "Ngập"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Thiếu"
          ]
        ]
      ]
    ],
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
      1,
      [
        "receive",
        "Dâng"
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
      2,
      [
        "receive",
        "Qua"
      ],
      [
        "say",
        "Qua màn"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Giỏ",
    "Nước",
    "Vạch",
    "i",
    "Món"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Món"
  ],
  "bugs": [
    {
      "path": [
        0,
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
    "list": "1,0,1,1",
    "say": "Qua màn",
    "x": -30,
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
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Giỏ sao. Ngọc hứng được thì giỏ tăng, ngọc rơi thì nước hồ dâng. Qua màn khi giỏ đủ ba mà nước chưa tới vạch.",
    "call": "Qua màn khi giỏ đủ trước lúc ngập",
    "alt": 4
  }
});
