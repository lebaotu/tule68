makeLesson("S321", {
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
        "Sát",
        99
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        30,
        "Dãy"
      ],
      [
        "push",
        4,
        "Dãy"
      ],
      [
        "say",
        "Chạm tâm"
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
            "Chấm"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Chấm"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        2,
        [
          [
            "if",
            [
              "<",
              [
                "math",
                "abs",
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
                "var",
                "Sát"
              ]
            ],
            [
              [
                "set",
                "Sát",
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
                "set",
                "Lần",
                [
                  "var",
                  "i"
                ]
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
        "set",
        "Điểm",
        [
          "-",
          10,
          [
            "var",
            "Sát"
          ]
        ]
      ],
      [
        "say",
        [
          "join",
          "Lần ",
          [
            "var",
            "Lần"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Sát",
    "Lần",
    "i",
    "Điểm"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i"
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
        "Sát",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Sát": 4,
    "Lần": 2,
    "Điểm": 6,
    "Khóa": 1,
    "list": "30,4",
    "say": "Lần 2",
    "x": -40,
    "startX": -40
  },
  "hint": "Sát bằng không:Đổi mốc sát từ 99 thành 0.",
  "positions": [
    [
      -40,
      20
    ],
    [
      80,
      40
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
    55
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
    "guide": "Bấm Bạn nhỏ. Bóng có hai vị trí, độ lệch là khoảng tới tâm. Vạch lưu lần gần tâm nhất và điểm bằng 10 trừ độ lệch đó.",
    "call": "Vạch lưu lần chạm sát nhất",
    "alt": 4
  }
});
