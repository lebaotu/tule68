makeLesson("S337", {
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
        "Làn",
        1
      ],
      [
        "set",
        "Chặn",
        0
      ],
      [
        "set",
        "Đổi",
        0
      ],
      [
        "set",
        "Ngang",
        -80
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        3,
        "Dãy"
      ],
      [
        "go",
        -80,
        -50
      ],
      [
        "say",
        "Đổi làn"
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
            "Làn"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Làn"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        3,
        [
          [
            "set",
            "Kế",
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
                "Kế"
              ],
              [
                "var",
                "Chặn"
              ]
            ],
            [
              [
                "say",
                "Vướng"
              ]
            ],
            [
              [
                "set",
                "Chặn",
                [
                  "var",
                  "Làn"
                ]
              ],
              [
                "set",
                "Làn",
                [
                  "var",
                  "Kế"
                ]
              ],
              [
                "add",
                "Đổi",
                1
              ],
              [
                "add",
                "Ngang",
                40
              ],
              [
                "go",
                [
                  "var",
                  "Ngang"
                ],
                [
                  "-",
                  [
                    "×",
                    [
                      "-",
                      [
                        "var",
                        "Làn"
                      ],
                      1
                    ],
                    50
                  ],
                  50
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
        "send",
        "Báo"
      ]
    ],
    [
      1,
      [
        "receive",
        "Báo"
      ],
      [
        "go",
        -140,
        [
          "-",
          [
            "×",
            [
              "-",
              [
                "var",
                "Chặn"
              ],
              1
            ],
            50
          ],
          50
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Báo"
      ],
      [
        "say",
        [
          "join",
          "Đổi ",
          [
            "var",
            "Đổi"
          ]
        ]
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "go",
        150,
        0
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Làn",
    "Chặn",
    "Đổi",
    "i",
    "Kế",
    "Ngang"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Kế"
  ],
  "bugs": [
    {
      "path": [
        2,
        3,
        2,
        1,
        3,
        0
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Chặn",
        [
          "var",
          "Kế"
        ]
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Làn": 3,
    "Chặn": 2,
    "Đổi": 2,
    "Kế": 3,
    "Ngang": 0,
    "Khóa": 1,
    "x": 0,
    "y": 50,
    "startX": -80,
    "otherY": 0,
    "list": "2,1,3",
    "say": "Đổi 2"
  },
  "hint": "Chặn nhầm làn:Đổi làn cũ đang lưu thành làn vừa tới.",
  "positions": [
    [
      -80,
      -50
    ],
    [
      -140,
      20
    ],
    [
      150,
      80
    ],
    [
      150,
      0
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    28
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Thỏ. Rùa chặn đúng làn vừa rời, nên trở lại làn đó thì không tính. Mỗi lần sang làn khác mới được cộng và tiến lên.",
    "call": "Thỏ đếm số lần đổi làn thành công",
    "alt": 4
  },
  "printBreak": {
    "2": 2
  }
});
