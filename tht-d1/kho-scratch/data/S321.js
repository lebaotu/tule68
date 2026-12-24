makeLesson("S321", {
  "scripts": [
    [
      2,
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
        "Giữ",
        0
      ],
      [
        "set",
        "Lần",
        0
      ],
      [
        "go",
        0,
        -30
      ],
      [
        "say",
        "Chạm tâm"
      ],
      [
        "loop",
        [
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
                "either",
                [
                  "pressed"
                ],
                [
                  [
                    "go",
                    [
                      "mx"
                    ],
                    -30
                  ],
                  [
                    "set",
                    "Giữ",
                    1
                  ]
                ],
                [
                  [
                    "if",
                    [
                      "=",
                      [
                        "var",
                        "Giữ"
                      ],
                      1
                    ],
                    [
                      [
                        "set",
                        "Khóa",
                        1
                      ],
                      [
                        "set",
                        "Sát",
                        [
                          "math",
                          "abs",
                          [
                            "pos"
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
                        "set",
                        "Lần",
                        1
                      ],
                      [
                        "say",
                        [
                          "join",
                          "Điểm ",
                          [
                            "var",
                            "Điểm"
                          ]
                        ]
                      ]
                    ]
                  ]
                ]
              ]
            ]
          ]
        ]
      ]
    ],
    [
      0,
      [
        "flag"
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
    "Khóa",
    "Sát",
    "Lần",
    "Giữ",
    "Điểm"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa",
    "Giữ"
  ],
  "bugs": [
    {
      "path": [
        0,
        7,
        1,
        0,
        2,
        0,
        3,
        0,
        2,
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "-",
        0,
        [
          "var",
          "Sát"
        ]
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": -40,
    "y": 20,
    "startX": -40,
    "Sát": 4,
    "Lần": 1,
    "Điểm": 6,
    "Giữ": 1,
    "Khóa": 1,
    "say": "Điểm 6"
  },
  "hint": "Trừ nhầm không:Đổi số trừ từ 10 thành 0.",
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
    "mode": "gesture",
    "target": 2,
    "taps": 1,
    "guide": "Giữ bóng rồi kéo ngang và thả. Thả ở x 4 thì lệch 4, điểm 6. Thả đúng tâm thì điểm 10. Thả ở x 30 thì điểm âm.",
    "call": "Vạch lưu lần chạm sát nhất",
    "alt": 4,
    "gestures": [
      {
        "kind": "drag",
        "path": [
          [
            0,
            -30
          ],
          [
            2,
            -30
          ],
          [
            4,
            -30
          ]
        ],
        "expect": {
          "x": -40,
          "y": 20,
          "startX": -40,
          "Sát": 4,
          "Lần": 1,
          "Điểm": 6,
          "Giữ": 1,
          "Khóa": 1,
          "say": "Điểm 6"
        }
      },
      {
        "kind": "drag",
        "path": [
          [
            0,
            -30
          ],
          [
            -2,
            -30
          ],
          [
            0,
            -30
          ]
        ],
        "expect": {
          "x": -40,
          "y": 20,
          "startX": -40,
          "Sát": 0,
          "Lần": 1,
          "Điểm": 10,
          "Giữ": 1,
          "Khóa": 1,
          "say": "Điểm 10"
        }
      },
      {
        "kind": "drag",
        "path": [
          [
            0,
            -30
          ],
          [
            10,
            -30
          ],
          [
            30,
            -30
          ]
        ],
        "expect": {
          "x": -40,
          "y": 20,
          "startX": -40,
          "Sát": 30,
          "Lần": 1,
          "Điểm": -20,
          "Giữ": 1,
          "Khóa": 1,
          "say": "Điểm -20"
        }
      }
    ]
  }
});
